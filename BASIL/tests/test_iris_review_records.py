"""Offline integrity checks only. No Iris runtime or research authorization."""
import hashlib
import json
from pathlib import Path
import re
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "BASIL/docs"
IRIS = DOCS / "agents/agent_08"
REVIEW = DOCS / "biological_review"
PIN = "7c0466b85024526f84eb38ba2ebbc383ad1de287"
CURRENT_PIN = "c92dc967857e264d7dc8bf249139167f2354ba6d"
ORIGINAL_MANIFEST_SHA256 = "a3573219de373b8a0ff43fc7ce7e7a1cae430dfe9a28dbb4b67133dd7b17cf70"


def read(path):
    return path.read_text(encoding="utf-8")


class ReviewEvidenceTests(unittest.TestCase):
    def test_inactive_advisor_only(self):
        registry = json.loads(read(IRIS.parent / "agent_registry.json"))
        self.assertEqual([r["id"] for r in registry["roles"]], [f"{i:02}" for i in range(1, 8)])
        advisor, = registry["advisors"]
        config = tomllib.loads(read(IRIS / "inactive/bio_advisor.toml"))
        self.assertEqual(advisor["agent_name"], config["name"])
        self.assertEqual(config["name"], "bio_advisor")
        self.assertEqual(set(config), {"name", "description", "model", "model_reasoning_effort",
                                        "developer_instructions"})
        self.assertEqual(config["model"], "gpt-6.3-astra")
        self.assertEqual(config["model_reasoning_effort"], "medium")
        self.assertIn("HYPOTHESIS / UNVERIFIED", config["developer_instructions"])
        self.assertIn("ESCALATE: needs-human-decision", config["developer_instructions"])
        self.assertEqual(tomllib.loads(read(IRIS / "inactive/host.toml")), {
            "model": config["model"], "model_reasoning_effort": "medium",
            "sandbox_mode": "read-only", "approval_policy": "never", "web_search": "disabled",
            "features": {"shell_tool": False, "multi_agent": False},
            "shell_environment_policy": {"inherit": "none"},
        })
        self.assertFalse((ROOT / ".codex/agents/bio_advisor.toml").exists())
        self.assertIn("**BLOCKED", read(IRIS / "READINESS.md"))

    def test_delivery_and_dependencies(self):
        tracker = read(REVIEW / "BRCA_REVIEW_TRACKER.md")
        rows = [[field.strip() for field in line.split("|")[1:-1]]
                for line in tracker.splitlines() if line.startswith("| BRCA-REV-")]
        self.assertEqual([r[0] for r in rows], [f"BRCA-REV-{i:03}" for i in range(1, 13)])
        self.assertEqual([r[2][:2] for r in rows], "04 06 07 01 02 03 08 04 05 06 07 04".split())
        self.assertEqual(rows[0][4], "BLOCKED")
        self.assertIn(PIN, tracker)
        ids = set()
        for index, row in enumerate(rows[1:6]):
            self.assertEqual(len(row), 9)
            self.assertEqual(row[4], "DELIVERED")
            route = "pull/574" if index < 2 else "issues/520"
            self.assertIn("github.com/AdamCankaya/PhDNeural/" + route, row[5])
            ids.add(re.search(r"#issuecomment-(\d+)", row[5])[1])
            self.assertEqual(row[6:8], ["—", "—"])
        self.assertEqual(len(ids), 5)
        for row in rows[6:]:
            self.assertEqual(row[4], "AWAITING DEPENDENCY")
        intake = read(REVIEW / "reviews/INTAKE.md")
        self.assertEqual(re.findall(r"^(\d+)\. ", intake, re.M), list(map(str, range(1, 15))))

    def test_consultation_aliases_preserve_decisions(self):
        gaps = read(REVIEW / "KNOWLEDGE_GAPS.md")
        aliases = re.findall(r"^\| BIO-(\d+) — ([^|]+)\| `(BD-\d+)`", gaps, re.M)
        self.assertEqual([(i, d) for i, _, d in aliases], [
            ("001", "BD-01"), ("002", "BD-01"), ("003", "BD-02"),
            ("004", "BD-02"), ("005", "BD-03"),
        ])
        for (_, topic, _), term in zip(aliases, [
            "research objective", "chronology", "pathological nodal endpoint",
            "low-volume disease", "population eligibility",
        ], strict=True):
            self.assertIn(term, topic)

    def manifest_rows(self, manifest, revision):
        rows = re.findall(r"^\| \[(BASIL/[^]]+)\]\(([^)]+)\) · ([a-f0-9]{40}) \| "
                          r"([a-f0-9]{64}) \|", manifest, re.M)
        self.assertEqual(len(rows), 12)
        self.assertEqual(len({r[0] for r in rows}), 12)
        for path, url, blob, digest in rows:
            with self.subTest(path=path):
                self.assertEqual(url, f"https://github.com/AdamCankaya/PhDNeural/blob/{revision}/{path}")
                self.assertTrue(path.endswith(".md") and ".." not in path)
        return {path: (blob, digest) for path, _, blob, digest in rows}

    def test_source_manifest(self):
        evidence = REVIEW / "evidence"
        original = read(evidence / "BRCA_REVIEW_SOURCE_MANIFEST.md")
        self.assertEqual(hashlib.sha256(original.encode("utf-8")).hexdigest(),
                         ORIGINAL_MANIFEST_SHA256)
        previous = self.manifest_rows(original, PIN)
        current = self.manifest_rows(read(evidence / "BRCA_REVIEW_SOURCE_MANIFEST_V2.md"),
                                     CURRENT_PIN)
        self.assertEqual(previous.keys(), current.keys())
        self.assertEqual(sum(previous[path] != current[path] for path in current), 7)
        for path, (blob, digest) in current.items():
            with self.subTest(path=path):
                data = (ROOT / path).read_bytes().replace(b"\r\n", b"\n")
                self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
                self.assertEqual(hashlib.sha1(b"blob %d\0" % len(data) + data,
                                              usedforsecurity=False).hexdigest(), blob)

    def test_relative_links(self):
        for folder in (IRIS, REVIEW):
            for path in folder.rglob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", read(path)):
                    if not link.startswith(("https://", "#")):
                        self.assertTrue((path.parent / link.split("#")[0]).is_file(), (path, link))
