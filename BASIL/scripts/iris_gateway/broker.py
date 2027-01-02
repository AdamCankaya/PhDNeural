"""Trusted side only. No listener, secret loader, or model-facing API."""
import datetime as dt
import http.client
import json
import re
import ssl
import time

from . import gateway as g

LIMIT = 256_000


def _unique(items):
    g.require(len(dict(items)) == len(items))
    return dict(items)


def _https(method, path, bearer, body=None):
    """Fixed origin, no redirects, ambient proxies, credential cache or retries."""
    conn = http.client.HTTPSConnection("api.github.com", timeout=2,
                                       context=ssl.create_default_context())
    try:
        headers = {"Authorization": "Bearer " + bearer, "User-Agent": "BASIL-Iris",
                   "Content-Type": "application/json", "Accept": "application/vnd.github+json"}
        conn.request(method, path, None if body is None else json.dumps(body), headers)
        response = conn.getresponse()
        if method == "DELETE":
            g.require(response.status == 204)
            return {}
        g.require(response.status == (201 if path.endswith("/access_tokens") else 200))
        data = response.read(LIMIT + 1)
        g.require(len(data) <= LIMIT)
        result = json.loads(data, object_pairs_hook=_unique)
        g.require(type(result) is dict)
        return result
    finally:
        conn.close()


def _scope(document, variables):
    if document == g.CATEGORY:
        g.require(variables == {"id": g.NODE})
    elif document == g.LOOKUP:
        g.require(variables in [{"id": v[0]} for v in g.TOPICS.values()])
    elif document == g.PARENT:
        g.require(set(variables) == {"id"} and re.fullmatch(r"DC_[A-Za-z0-9_-]{8,96}", variables["id"]))
    elif document == g.CREATE:
        g.require(variables == {"input": {"repositoryId": g.NODE, "categoryId": g.GENERAL,
                                           "title": g.TITLE, "body": g.desk()}})
    elif document == g.ADD:
        g.require(set(variables) == {"input"})
        data = variables["input"]
        g.require(set(data) in ({"discussionId", "body"}, {"discussionId", "body", "replyToId"}))
        g.require(data["discussionId"] in {v[0] for v in g.TOPICS.values()})
        g.require(data["body"] in {g.card_body(k) for k in g.CARDS})
        if "replyToId" in data:
            _scope(g.PARENT, {"id": data["replyToId"]})
    else:
        raise PermissionError("unknown operation")


class AppBroker:
    """One trusted gateway request per instance. Operator supplies three protected services.

    sign returns a short-lived App JWT. inventory must independently attest the full
    installation, not just the scoped token. admitted checks current revocation state.
    No part of this interface may be exposed directly to Iris.
    """

    def __init__(self, app, installation, *, sign, inventory, admitted, transport=_https):
        g.require(all(type(n) is int and n > 0 for n in (app, installation)))
        self.app, self.installation = app, installation
        self.sign, self.inventory, self.admitted = sign, inventory, admitted
        self.http = transport

    def _proof(self):
        g.require(self.admitted() is True)
        jwt = self.sign(self.app, int(time.time()), 120)
        g.require(type(jwt) is str and jwt and not any(c.isspace() for c in jwt))
        app = self.http("GET", "/app", jwt)
        g.require(app["id"] == self.app and app["slug"] == "basil-iris-advisor")
        g.require(app["permissions"] == g.PERMISSIONS and app["events"] == [])
        path = f"/app/installations/{self.installation}"
        inst = self.http("GET", path, jwt)
        g.require(inst["id"] == self.installation and inst["app_id"] == self.app)
        g.require(inst["permissions"] == g.PERMISSIONS and inst["suspended_at"] is None)
        g.require(inst["repository_selection"] == "selected" and inst["events"] == [])
        g.require(self.inventory(self.app, self.installation) == [g.NUMBER])
        return jwt, path

    def attestation(self):
        # Installation preflight only. Token scope is independently enforced before GraphQL.
        self._proof()
        return dict(app=self.app, installation=self.installation, bot="basil-iris-advisor[bot]",
                    suspended=False, selection="selected", repositories=[g.NUMBER],
                    permissions=dict(g.PERMISSIONS))

    def execute(self, document, variables, *, expires):
        g.require(0 < expires - time.time() <= 900)
        _scope(document, variables)
        jwt, path = self._proof()
        response = self.http("POST", path + "/access_tokens", jwt,
                             {"repository_ids": [g.NUMBER], "permissions": dict(g.PERMISSIONS)})
        token = response["token"]
        g.require(type(token) is str and token and not any(c.isspace() for c in token))
        try:
            expiry = dt.datetime.fromisoformat(response["expires_at"])
            g.require(expiry.tzinfo and 5 < expiry.timestamp() - time.time() <= 3610)
            g.require(response["permissions"] == g.PERMISSIONS)
            repos = self.http("GET", "/installation/repositories", token)
            g.require(repos["total_count"] == 1 and len(repos["repositories"]) == 1)
            repo, = repos["repositories"]
            g.require(repo["id"] == g.NUMBER and repo["full_name"] == g.REPO)
            g.require(repo["private"] is False and repo["archived"] is False)
            g.require(self.admitted() is True)
            g.require(0 < expires - time.time() <= 900)
            return self.http("POST", "/graphql", token, {"query": document, "variables": variables})
        finally:
            self.http("DELETE", "/installation/token", token)
