"""Offline rehearsal only. No CLI, provider, private ledger or network access."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from .core import check_output, context
from .demo import fabricated
from .ledger import Ledger, MemoryStore, require
from .policy import make_request


def rehearse(*, released=True, stop=False, decision="reviewed"):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        registry = fabricated(root)
        revision = "b" * 40
        rid = str(uuid4())
        q = make_request("04", "03", revision, rid)
        require(q["template"] == "review" and q["scope"] == [] and
                q["retries"] == 0 and q["continuation"] == "none")
        store = MemoryStore()
        store.state["disabled"] = False  # Isolated fixture only.
        ledger = Ledger(store)
        ledger.local("03", "fixture-03", "local03", "claim")
        if released:
            ledger.local("03", "fixture-03", "local03", "release")
        level, _ = context(root, q, "fixture-04", {"fixture-04": "04"},
                           revision, registry, {})
        require(level == 1)
        run = "fixture-" + rid
        ledger.start(q, run)
        try:
            result = check_output(root, q, json.dumps(dict(request_id=rid, decision=decision)), level)
            require(not result["files"])
        except Exception:
            ledger.quarantine(rid, run)
            raise
        if stop:
            store.state["disabled"] = True
        state = ledger.finish(rid, run, "complete" if decision == "reviewed" else "blocked",
                              dict(verified=decision == "reviewed", files=[]))
        return dict(mock=True, request_id=rid, requester="04", target="03",
                    working_group=None, milestone=q["milestone"], template=q["template"],
                    revision=revision, scope=q["scope"], authority="fixture only",
                    started=store.state["requests"][rid]["attempts"][0]["start"],
                    acknowledgement=None, run=run, state=state, verified=state == "complete",
                    blocker="suspended" if stop else None if state == "complete" else "review required",
                    ownership=store.state["owners"]["03"]["kind"],
                    model_calls=0, remote_writes=0, api_budget_usd=0, continuation=False)


if __name__ == "__main__":
    print(json.dumps(rehearse(), sort_keys=True))
