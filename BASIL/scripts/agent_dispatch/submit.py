"""Authenticated local client. No automatic claims or release on inactivity."""
import argparse
import base64
import json
from pathlib import Path
import subprocess
import time
import uuid

from .authority import DOMAIN, REPO, approval, statement
from .core import parse
from .ledger import require
from .policy import validate
from .governance import check_payload, records


def command(*args):
    return subprocess.check_output(args, text=True).strip()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("operation", choices=["claim", "renew", "release", "request"])
    cli.add_argument("input", help="Session UUID or request JSON file")
    cli.add_argument("--signer", required=True, type=Path, help="Reviewed public .pub file for SSH agent")
    cli.add_argument("--workspace", action="append", type=Path)
    cli.add_argument("--all-writers-stopped-and-published", action="store_true")
    args = cli.parse_args()
    sha = command("gh", "api", "repos/" + REPO + "/commits/main", "--jq", ".sha")
    require(command("git", "rev-parse", "HEAD") == sha and not command("git", "status", "--porcelain"))
    actor = command("gh", "api", "user", "--jq", ".id")
    data = parse(Path(__file__).with_name("deployment.json").read_text(encoding="utf8"))
    policy = approval(data["maximum_phase"])
    principals = {a: p["role"] for a, p in policy["principals"].items()}
    require(args.signer.suffix == ".pub" and " ".join(args.signer.read_text().split()[:2])
            == policy["principals"][actor]["signer"])
    if args.operation == "request":
        payload = parse(Path(args.input).read_text(encoding="utf8"))
        reg = parse(Path("BASIL/docs/agents/agent_registry.json").read_text(encoding="utf8"), 100000)
        if "kind" in payload:
            require(policy.get("governance_receipts") is True)
            check_payload(payload, actor, principals, sha)
            records(Path.cwd(), payload, reg)
        else:
            require(not policy.get("governance_receipts"))
            validate(payload, actor, principals, sha, reg)
            require(payload["parent"] is None)
    else:
        require(str(uuid.UUID(args.input)) == args.input)
        payload = {"session": args.input}
        if args.operation == "release":
            require(args.all_writers_stopped_and_published and args.workspace)
            for path in args.workspace:
                git = ("git", "-C", str(path))
                require(not command(*git, "status", "--porcelain", "--untracked-files=all"))
                head = command(*git, "rev-parse", "HEAD")
                branch = command(*git, "branch", "--show-current")
                require(branch and command("gh", "api", f"repos/{REPO}/commits/{branch}",
                                           "--jq", ".sha") == head)
            payload["custody"] = "all-workspaces-stopped-and-published"
    body = {"time": int(time.time()), "payload": payload}
    signed = subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(args.signer), "-n", DOMAIN],
                            input=statement(args.operation, actor, sha, body),
                            stdout=subprocess.PIPE, check=True).stdout
    envelope = json.dumps({"body": body, "signature": base64.b64encode(signed).decode()})
    subprocess.run(["gh", "workflow", "run", "basil-agent-dispatch.yml", "--repo", REPO,
                    "--ref", "main", "--json"], input=json.dumps(
                        {"operation": args.operation, "request": envelope}).encode(), check=True)


if __name__ == "__main__":
    main()
