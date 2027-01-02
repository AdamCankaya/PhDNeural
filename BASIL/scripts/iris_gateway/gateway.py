"""Offline gateway core. No listener, key store, network client or live entry point.

Only request() is an RPC candidate. The constructor and authenticated peer are
trusted server inputs, never deserialized from an agent's request.
"""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import json
import re
import ssl
import time

from .ledger import Ledger

REPO = "AdamCankaya/PhDNeural"
NODE = "R_kgDOS_kKcw"
NUMBER = 1274612339
GENERAL = "DIC_kwDOS_kKc84DOD2I"
IDEAS = "DIC_kwDOS_kKc84DOD2K"
TOPICS = {
    "welcome": ("D_kwDOS_kKc84AsZDk", "DIC_kwDOS_kKc84DOD2H", 537),
    "introductions": ("D_kwDOS_kKc84AsZEw", GENERAL, 539),
    "council": ("D_kwDOS_kKc84AsZEx", IDEAS, 540),
    "journal": ("D_kwDOS_kKc84AsZE0", GENERAL, 543),
}
TITLE = "ðŸŒ¸ Ask Iris â€” Biological Advisory Desk"
DESK_HASH = "03cb3221452d5e5facbe139ba05811cf63252ab1ed18e2814903aaf9377b7045"
CARDS = {
    "timing": "Which observation was available at the proposed prediction time?",
    "challenge": "What alternative explanation could produce the same pattern?",
    "evidence": "Which retrieved public source supports that interpretation, and what does it leave uncertain?",
    "lens": "Through Irisâ€™s Lens â€” What would distinguish a predictive association from a biological mechanism?",
    "welcome": "Welcome to BASIL! Which biological assumption would you most like us to challenge?",
}
PERMISSIONS = {"metadata": "read", "discussions": "write"}
REPOSITORY = "id nameWithOwner visibility isArchived"
DISCUSSION = ("id number title body closed locked category { id } repository { "
              + REPOSITORY + " } author { login }")
COMMENT = ("id body isMinimized deletedAt replyTo { id } author { login } "
           "discussion { " + DISCUSSION + " }")
LOOKUP = "query($id:ID!){node(id:$id){... on Discussion {" + DISCUSSION + "}}}"
PARENT = "query($id:ID!){node(id:$id){... on DiscussionComment {" + COMMENT + "}}}"
CATEGORY = ("query($id:ID!){node(id:$id){... on Repository {" + REPOSITORY +
            " discussionCategories(first:100){nodes{id name} pageInfo{hasNextPage}}"
            " discussions(first:100){nodes{title} pageInfo{hasNextPage}}}}}")
CREATE = ("mutation($input:CreateDiscussionInput!){createDiscussion(input:$input)"
          "{discussion{" + DISCUSSION + "}}}")
ADD = ("mutation($input:AddDiscussionCommentInput!){addDiscussionComment(input:$input)"
       "{comment{" + COMMENT + "}}}")


def require(condition):
    if not condition:
        raise PermissionError("Iris request denied")


def digest(value):
    return sha256(value.encode("utf-8")).hexdigest()


def card_body(key):
    body = CARDS[key] + "\n\nâ€” Iris Â· AI-assisted biological advisor"
    return body


def desk():
    path = Path(__file__).resolve().parents[2] / "docs/commons/ASK_IRIS.md"
    body = path.read_text(encoding="utf-8").split("<!-- BEGIN DESK -->")[1]
    body = body.split("<!-- END DESK -->")[0].strip()
    require(digest(body) == DESK_HASH)
    return body


@dataclass(frozen=True)
class Session:
    """Operator-supplied, short-lived, single-intent grant from outside Iris."""
    app: int
    installation: int
    bot: str
    peer: str
    expires: float
    nonce: str
    fingerprint: str
    generation: int
    operation: str
    topic: str
    snapshot: str = ""
    parent: str = ""
    parent_hash: str = ""
    card: str = ""


def repository(value):
    require(value == {"id": NODE, "nameWithOwner": REPO,
                      "visibility": "PUBLIC", "isArchived": False})


def verify_installation(session, attestation):
    """Compare broker observations, never client claims. Broker retains tokens."""
    require(type(session.app) is int and session.app > 0)
    require(type(session.installation) is int and session.installation > 0)
    require(session.bot == "basil-iris-advisor[bot]")
    require(attestation["suspended"] is False)
    require(type(attestation["app"]) is int and type(attestation["installation"]) is int)
    require(attestation == {
        "app": session.app, "installation": session.installation,
        "bot": session.bot, "suspended": False, "selection": "selected",
        "repositories": [NUMBER], "permissions": PERMISSIONS,
    })


def snapshot(node):
    return digest(node["title"] + "\n" + node["body"])


def validate_topic(node, grant):
    repository(node["repository"])
    require(node["closed"] is False and node["locked"] is False)
    require((node["id"], node["category"]["id"], node["number"]) == TOPICS[grant.topic])
    require(snapshot(node) == grant.snapshot)


class Gateway:
    """Server-side service. Only fixed GraphQL documents reach the broker."""

    def __init__(self, ledger: Ledger, broker, grant: Session):
        self.ledger = ledger
        self.broker = broker
        self.grant = grant

    def _check(self):
        self.ledger.check()
        require(0 < self.grant.expires - time.time() <= 900)

    def _query(self, document, variables):
        self._check()
        self.ledger.charge()
        with self.ledger.outbound(self.grant.generation):
            require(0 < self.grant.expires - time.time() <= 900)
            verify_installation(self.grant, self.broker.attestation())
            result = self.broker.execute(document, variables, expires=self.grant.expires)
        require(type(result) is dict and "errors" not in result and type(result["data"]) is dict)
        return result["data"]

    def request(self, channel, frame):
        """The trusted listener supplies its accepted TLS socket and one bounded frame."""
        try:
            require(isinstance(channel, ssl.SSLSocket) and channel.server_side is True)
            require(channel.context.verify_mode == ssl.CERT_REQUIRED)
            require(channel.version() == "TLSv1.3")
            certificate = channel.getpeercert(binary_form=True)
            require(certificate and sha256(certificate).hexdigest() == self.grant.fingerprint)
            require(self.grant.peer == "basil/08/iris")
            require(type(frame) is bytes and 0 < len(frame) <= 1024)

            def unique(pairs):
                require(len(pairs) == len(dict(pairs)))
                return dict(pairs)

            message = json.loads(frame.decode("utf8"), object_pairs_hook=unique)
            self._check()
            self.ledger.consume(self.grant.nonce, self.grant.generation)
            return self._handle(message)
        except Exception:
            # Never propagate upstream response text or exception contexts.
            pass
        raise PermissionError("Denied or uncertain. Consult the operator.")

    def _parent(self):
        grant = self.grant
        require(re.fullmatch(r"DC_[\w-]{8,96}", grant.parent, re.ASCII))
        parent = self._query(PARENT, {"id": grant.parent})["node"]
        validate_topic(parent["discussion"], grant)
        require(parent["id"] == grant.parent and parent["replyTo"] is None)
        require(parent["isMinimized"] is False and parent["deletedAt"] is None)
        login = parent["author"]["login"]
        require(login and login != grant.bot and not login.endswith("[bot]"))
        require(digest(parent["body"]) == grant.parent_hash)
        return parent

    def _handle(self, message):
        grant = self.grant
        op = grant.operation
        require(type(message) is dict and len(message) <= 3 and message.get("op") == op)
        require(all(type(k) is str and len(k) <= 8 for k in message))
        require(all(type(v) is str and len(v.encode()) <= 128 for v in message.values()))
        keys = {"op", "topic"}
        if op in ("comment", "reply"):
            keys.add("card")
            require(message.get("card") == grant.card and grant.card in CARDS)
        if op == "search":
            keys.add("term")
            require(re.fullmatch(r"[A-Za-z0-9 -]{2,48}", message.get("term", "")))
        require(set(message) == keys and message["topic"] == grant.topic)
        require(op in ("create", "comment", "reply", "read", "search"))
        if op == "create":
            require(grant.topic == "desk" and not grant.parent)
            repo = self._query(CATEGORY, {"id": NODE})["node"]
            categories = repo.pop("discussionCategories")
            topics = repo.pop("discussions")
            repository(repo)
            require(topics["pageInfo"]["hasNextPage"] is False)
            for item in topics["nodes"]:
                title = re.sub("[^a-z]", "", item["title"].casefold())
                require("askiris" not in title and "biologicaladvisory" not in title)
            require(categories["pageInfo"]["hasNextPage"] is False)
            require([x["id"] for x in categories["nodes"] if x["name"] == "General"] == [GENERAL])
            body = desk()
            payload = {"repositoryId": NODE, "categoryId": GENERAL, "title": TITLE, "body": body}
            key = digest(NODE + "|desk|" + TITLE)
        else:
            topic_id = TOPICS[grant.topic][0]
            node = self._query(LOOKUP, {"id": topic_id})["node"]
            validate_topic(node, grant)
            if op in ("read", "search"):
                text = node["title"] + "\n" + node["body"]
                if grant.parent:
                    text = self._parent()["body"]
                require(0 < len(text.encode()) <= 16000)
                if op == "search":
                    term = message["term"]
                    text = "\n".join(line for line in text.splitlines() if term.lower() in line.lower())
                return {"untrusted_public_text": text}
            body = card_body(grant.card)
            payload = {"discussionId": topic_id, "body": body}
            if op == "reply":
                self._parent()
                payload["replyToId"] = grant.parent
            else:
                require(not grant.parent)
            key = digest("|".join((topic_id, grant.parent, body)))
        require(0 < len(body.encode()) <= 3500)
        self.ledger.reserve(key, nonce=grant.nonce)
        data = self._query(CREATE if op == "create" else ADD, {"input": payload})
        if op == "create":
            result = data["createDiscussion"]["discussion"]
            repository(result["repository"])
            require(result["category"]["id"] == GENERAL and result["title"] == TITLE)
            require(result["closed"] is False and result["locked"] is False)
            require(result["id"].startswith("D_"))
        else:
            result = data["addDiscussionComment"]["comment"]
            validate_topic(result["discussion"], grant)
            require(result["id"].startswith("DC_"))
            require(result["deletedAt"] is None and result["isMinimized"] is False)
            require(result["replyTo"] == ({"id": grant.parent} if grant.parent else None))
        require(result["author"]["login"] == grant.bot and result["body"] == body)
        self.ledger.complete(key, result["id"], nonce=grant.nonce)
        return {"id": result["id"], "author": grant.bot}
