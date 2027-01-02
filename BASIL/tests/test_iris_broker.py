"""Synthetic transport, no keys or GitHub traffic."""
import datetime as dt
import unittest
import time
import sys
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.iris_gateway import gateway as g
from scripts.iris_gateway.broker import AppBroker, _https, _scope


class BrokerTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.app = dict(id=12, slug="basil-iris-advisor", permissions=dict(g.PERMISSIONS), events=[])
        self.inst = dict(id=34, app_id=12, permissions=dict(g.PERMISSIONS), events=[],
                         repository_selection="selected", suspended_at=None)
        self.repo = dict(id=g.NUMBER, full_name=g.REPO, private=False, archived=False)
        self.expiry = dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=59)
        self.perms = dict(g.PERMISSIONS)
        self.broker = AppBroker(12, 34, sign=lambda *_: "fixture-app",
                                inventory=lambda *_: [g.NUMBER], admitted=lambda: True,
                                transport=self.transport)

    def transport(self, method, path, auth, body=None):
        self.calls.append((method, path))
        if path.startswith("/app"):
            self.assertEqual(auth, "fixture-app")
        else:
            self.assertEqual(auth, "fixture-installation")
        if path == "/app":
            return self.app
        if path == "/app/installations/34":
            return self.inst
        if path == "/app/installations/34/access_tokens":
            self.assertEqual(body, {"repository_ids": [g.NUMBER], "permissions": g.PERMISSIONS})
            return dict(token="fixture-installation", expires_at=self.expiry.isoformat(),
                        permissions=self.perms)
        if path == "/installation/repositories":
            return dict(total_count=1, repositories=[self.repo])
        if path == "/graphql":
            return {"data": {}}
        self.assertEqual((method, path), ("DELETE", "/installation/token"))

    def run_one(self):
        return self.broker.execute(g.CATEGORY, {"id": g.NODE}, expires=time.time()+120)

    def test_one_scoped_operation(self):
        self.assertEqual(self.run_one(), {"data": {}})
        self.assertEqual(self.calls[-2:], [("POST", "/graphql"), ("DELETE", "/installation/token")])

    def test_deny_unknown_content_and_routes_before_signing(self):
        for query, data in [("mutation {}", {}), (g.LOOKUP, {"id": "other"}),
                            (g.PARENT, {"id": "DC_invalid!"}), (g.CATEGORY, {"id": "elsewhere"}),
                            (g.ADD, {"input": {"discussionId": g.TOPICS["journal"][0],
                                               "body": "unreviewed"}}),
                            (g.CREATE, {"input": {"title": "another desk"}})]:
            with self.assertRaises(PermissionError):
                self.broker.execute(query, data, expires=time.time()+120)
        self.assertFalse(self.calls)

    def test_all_fixed_payloads(self):
        _scope(g.CREATE, {"input": dict(repositoryId=g.NODE, categoryId=g.GENERAL,
                                        title=g.TITLE, body=g.desk())})
        for node, _, _ in g.TOPICS.values():
            _scope(g.LOOKUP, {"id": node})
            for card in g.CARDS:
                _scope(g.ADD, {"input": dict(discussionId=node, body=g.card_body(card),
                                             replyToId="DC_fabricated12")})

    def test_deny_inventory_and_suspension(self):
        self.broker.inventory = lambda *_: [g.NUMBER, 8]
        with self.assertRaises(PermissionError):
            self.run_one()
        self.broker.inventory = lambda *_: [g.NUMBER]
        self.inst["suspended_at"] = "now"
        with self.assertRaises(PermissionError):
            self.run_one()
        self.assertNotIn(("POST", "/graphql"), self.calls)

    def test_deny_and_revoke(self):
        for case in ("extra", "expired", "private", "stopped", "foreign"):
            with self.subTest(case=case):
                self.setUp()
                if case == "extra":
                    self.perms["issues"] = "read"
                elif case == "expired":
                    self.expiry -= dt.timedelta(hours=2)
                elif case == "foreign":
                    self.repo["id"] = 1
                elif case == "private":
                    self.repo["private"] = True
                else:
                    self.broker.admitted = Mock(side_effect=[True, False])
                with self.assertRaises(PermissionError):
                    self.run_one()
                self.assertNotIn(("POST", "/graphql"), self.calls)
                self.assertEqual(self.calls[-1], ("DELETE", "/installation/token"))

    def test_no_redirect_or_oversize_response(self):
        with patch("http.client.HTTPSConnection") as connection:
            response = connection.return_value.getresponse.return_value
            response.status = 302
            with self.assertRaises(PermissionError):
                _https("GET", "/app", "fixture")
            response.status = 200
            response.read.return_value = b"x" * 256001
            with self.assertRaises(PermissionError):
                _https("GET", "/app", "fixture")
            self.assertEqual(connection.return_value.request.call_count, 2)
