"""Validate bounded Codex output and publish it from an isolated Git tree.

Model output is data only. This module never executes commands from it.
"""
from __future__ import annotations

import base64
import json
import re
import urllib.error
import urllib.request

from .ledger import NoRedirect
from pathlib import Path, PurePosixPath

PROTECTED = re.compile(r"(^|/)(\.github/workflows/|BASIL/docs/agents/|BASIL/scripts/agent_dispatch/|BASIL/docs/plans/RESEARCH_INTEGRITY\.md|BASIL/verification/|.*(?:authorization|security|protection|secret).*)", re.I)
SENSITIVE = re.compile(r"(?i)(-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|\b(?:patient|mrn|ssn)[-_ ]?(?:id|identifier)?\s*[:=]\s*[A-Za-z0-9-]{5,})")


def _safe_path(value: object) -> str:
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value:
        raise ValueError("invalid path")
    p = PurePosixPath(value)
    if p.is_absolute() or any(x in ("", ".", "..") for x in value.split("/")):
        raise ValueError("invalid path")
    return p.as_posix()


def validate_result(request: dict, raw: str, level: int) -> dict:
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result
    try:
        obj = json.loads(raw, object_pairs_hook=unique_pairs)
    except Exception as exc:
        raise ValueError("invalid result JSON") from exc
    if not isinstance(obj, dict) or set(obj) != {"version", "request_id", "status", "summary", "evidence", "blockers", "files"}:
        raise ValueError("invalid result fields")
    if obj["version"] != "1.0" or obj["request_id"] != request.get("request_id"):
        raise ValueError("result identity mismatch")
    if obj["status"] not in ("complete", "blocked", "failed") or not isinstance(obj["summary"], str) or not obj["summary"].strip():
        raise ValueError("invalid result status")
    if not isinstance(obj["evidence"], list) or not all(isinstance(x, str) and x for x in obj["evidence"]):
        raise ValueError("invalid evidence")
    if not isinstance(obj["blockers"], list) or not all(isinstance(x, str) for x in obj["blockers"]):
        raise ValueError("invalid blockers")
    if not isinstance(obj["files"], dict):
        raise ValueError("invalid files")
    if level == 1:
        if obj["files"]:
            raise ValueError("review cannot modify files")
    elif level == 2:
        scope = {_safe_path(p) for p in request.get("scope", [])}
        template = request.get("template")
        expected = {"reconcile-doc": {f"BASIL/docs/dispatch_notes/agent_{request.get('target')}.md"},
                    "test-fix": {f"BASIL/tests/dispatch_cases/agent_{request.get('target')}.json"}}
        if template not in expected or scope != expected[template] or set(obj["files"]) != scope:
            raise ValueError("result files exceed authorized scope")
        for name, content in obj["files"].items():
            p = _safe_path(name)
            if p not in scope or PROTECTED.search(p) or not isinstance(content, str) or not content.strip() or len(content.encode("utf-8")) > 100_000:
                raise ValueError("unsafe file change")
            if SENSITIVE.search(content) or re.search(r"(?m)^(?:<<<<<<<|=======|>>>>>>>)", content):
                raise ValueError("unsafe file content")
            if template == "reconcile-doc":
                lines = content.splitlines()
                if not content.endswith("\n") or len(lines) > 40 or not lines or lines[0] != f"# Agent {request['target']} dispatch note":
                    raise ValueError("invalid dispatch note")
                if any(len(line) > 180 or not re.fullmatch(r"(?:# Agent [0-9]{2} dispatch note|## (?:Finding|Evidence|Action|Status)|- (?:Verified|Pending|Blocked): [A-Za-z0-9 .,()_/#-]+)", line) for line in lines):
                    raise ValueError("invalid dispatch note content")
            else:
                try:
                    case = json.loads(content, object_pairs_hook=unique_pairs)
                except Exception as exc:
                    raise ValueError("invalid fabricated test case") from exc
                if set(case) != {"version", "case_id", "scenario", "expected"} or case["version"] != "1.0" or not re.fullmatch(r"fabricated-[a-z0-9-]{1,40}", case["case_id"]) or case["scenario"] not in ("missing-provenance", "mixed-origin", "invalid-timing", "class-order") or case["expected"] != "reject":
                    raise ValueError("invalid fabricated test case")
    else:
        raise ValueError("invalid authorization level")
    if SENSITIVE.search(obj["summary"] + "\n" + "\n".join(obj["evidence"] + obj["blockers"])):
        raise ValueError("sensitive result content")
    return obj


def verify_tree(root: str | Path, request: dict, result: dict) -> None:
    base = Path(root).resolve(strict=True)
    for raw in result["files"]:
        rel = _safe_path(raw)
        if PROTECTED.search(rel):
            raise ValueError("protected path")
        dest = base.joinpath(*PurePosixPath(rel).parts)
        cur = base
        for part in PurePosixPath(rel).parts:
            cur = cur / part
            if cur.is_symlink() or getattr(cur, "is_junction", lambda: False)():
                raise ValueError("linked path")
        if dest.exists() and (not dest.is_file() or dest.stat().st_nlink != 1):
            raise ValueError("non-file destination")
        if dest.exists() and dest.read_text(encoding="utf-8") == result["files"][raw]:
            raise ValueError("no-op file change")


def apply_result(root: str | Path, request: dict, result: dict) -> None:
    verify_tree(root, request, result)
    base = Path(root).resolve(strict=True)
    for name, content in result["files"].items():
        dest = base.joinpath(*PurePosixPath(name).parts)
        missing = []
        parent = dest.parent
        while parent != base and not parent.exists():
            missing.append(parent)
            parent = parent.parent
        if parent.is_symlink() or not parent.is_dir():
            raise ValueError("unsafe parent path")
        for directory in reversed(missing):
            directory.mkdir()
        dest.write_text(content, encoding="utf-8", newline="\n")


def publish(request: dict, result: dict, repo: str, token: str) -> dict:
    """Publish validated files as a new commit and draft PR using Git Data API."""
    validate_result(request, json.dumps(result), 2)
    if result["status"] != "complete" or repo != "AdamCankaya/PhDNeural":
        raise ValueError("unapproved publication")
    if not token or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        raise ValueError("invalid publication credentials")
    if not result["files"] or request.get("branch") != f"dispatch/{request.get('target')}/{request.get('request_id')}":
        raise ValueError("invalid publication scope")
    if not re.fullmatch(r"[0-9a-f]{40}", str(request.get("revision", ""))):
        raise ValueError("invalid base revision")
    root = f"https://api.github.com/repos/{repo}"
    def api(method: str, endpoint: str, data: dict | None = None) -> dict:
        payload = json.dumps(data).encode() if data is not None else None
        req = urllib.request.Request(root + endpoint, data=payload, method=method, headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json"})
        try:
            with urllib.request.build_opener(NoRedirect).open(req, timeout=15) as res:
                if res.geturl() != root + endpoint:
                    raise ValueError("GitHub API redirected")
                return json.load(res)
        except (urllib.error.HTTPError, urllib.error.URLError) as exc:
            raise ValueError("GitHub publication failed closed") from exc
    if api("GET", "/git/ref/heads/main")["object"]["sha"] != request["revision"]:
        raise ValueError("base revision moved")
    blobs = []
    for name, content in sorted(result["files"].items()):
        _safe_path(name)
        b = api("POST", "/git/blobs", {"content": base64.b64encode(content.encode()).decode(), "encoding": "base64"})
        blobs.append({"path": name, "mode": "100644", "type": "blob", "sha": b["sha"]})
    base_tree = api("GET", "/git/commits/" + request["revision"])["tree"]["sha"]
    tree = api("POST", "/git/trees", {"base_tree": base_tree, "tree": blobs})
    commit = api("POST", "/git/commits", {"message": f"BASIL dispatch {request['request_id']}", "tree": tree["sha"], "parents": [request["revision"]]})
    api("POST", "/git/refs", {"ref": "refs/heads/" + request["branch"], "sha": commit["sha"]})
    pr = api("POST", "/pulls", {"title": f"[BASIL dispatch] {request['request_id']}", "head": request["branch"], "base": "main", "draft": True, "body": f"Bounded automated task {request['request_id']}. Review and verify before merge."})
    return {"commit": commit["sha"], "pr": int(pr["number"])}
