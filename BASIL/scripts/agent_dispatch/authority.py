"""Reviewed actor policy and role-local attestations. No private keys in CI."""
import base64
import json
import re
import subprocess
import tempfile
import time
from pathlib import Path

from .core import parse
from .ledger import require

POLICY = Path(__file__).with_name("deployment.json")
DOMAIN = "basil-dispatch-v1"
REPO = "AdamCankaya/PhDNeural"


def approval(phase):
    require(POLICY.resolve() == POLICY)
    data = parse(POLICY.read_text(encoding="utf8"))
    require(type(data["maximum_phase"]) is int and 3 <= phase <= data["maximum_phase"] <= 5)
    require(type(data.get("governance_receipts", False)) is bool)
    if data.get("governance_receipts"):
        require(phase == data["maximum_phase"] == 3 and data["writers"] == [])
    for n in range(1, phase):
        require(re.fullmatch(r"https://github\.com/AdamCankaya/PhDNeural/(actions/runs|pull)/[1-9]\d*",
                             data["evidence"][str(n)]))
    ids, keys = set(), set()
    for actor, record in data["principals"].items():
        require(re.fullmatch("[1-9][0-9]*", actor) and actor != "41898282")
        require(re.fullmatch("0[1-7]", record["role"]) and record["role"] not in ids)
        key = record["signer"]
        require(re.fullmatch("ssh-ed25519 [A-Za-z0-9+/]{68}", key) and key not in keys)
        ids.add(record["role"])
        keys.add(key)
    require(ids and set(data["writers"]) <= ids)
    return data


def statement(operation, actor, sha, body):
    return json.dumps([REPO, operation, actor, sha, body], sort_keys=True,
                      separators=(",", ":")).encode()


def authenticate(operation, actor, sha, envelope, policy):
    require(operation in {"claim", "renew", "release", "request"})
    signer = policy["principals"][actor]["signer"]
    require(set(envelope) == {"body", "signature"} and type(envelope["body"]) is dict)
    body = envelope["body"]
    require(set(body) == {"time", "payload"} and type(body["time"]) is int
            and 0 <= time.time() - body["time"] <= 900)
    with tempfile.TemporaryDirectory() as tmp:
        key, sig = Path(tmp, "signers"), Path(tmp, "proof")
        key.write_text(actor + " " + signer + "\n", encoding="ascii")
        sig.write_bytes(base64.b64decode(envelope["signature"], validate=True))
        outcome = subprocess.run(
            ["ssh-keygen", "-Y", "verify", "-f", str(key), "-I", actor, "-n", DOMAIN, "-s", str(sig)],
            input=statement(operation, actor, sha, body), capture_output=True, timeout=8)
        require(outcome.returncode == 0)
    return body["payload"]
