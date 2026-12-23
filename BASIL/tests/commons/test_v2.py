"""Offline contracts for Commons. Browser data must match the reviewed bank."""

import json
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/commons"
ART = ROOT / "assets/agents"
NAMES = ["Atlas", "Ada", "Max", "Sentinel", "Sage", "Athena", "Clara"]


def test_profiles_and_images():
    images = set()
    gallery = (DOC / "GALLERY.md").read_text(encoding="utf8")
    guides = list((DOC / "features").glob("*.md"))
    assert len(guides) == 8
    for number, name in enumerate(NAMES, 1):
        key = name.lower()
        profile = DOC / f"features/profiles/{key}.md"
        assert profile.read_text(encoding="utf8").startswith(f"# 0{number} — {name}")
        assert (
            sum(
                f"{key}/feature.png" in p.read_text(encoding="utf8")
                for p in guides
                if p.name != "README.md"
            )
            == 1
        )
        for pose in range(4):
            for size in [128, 512] if pose else [1080]:
                path = f"expressions/{pose}-{size}.png" if pose else "feature.png"
                assert f"{key}/{path}" in gallery
                data = (ART / key / path).read_bytes()
                assert data.startswith(b"\x89PNG\r\n\x1a\n")
                assert struct.unpack(">II", data[16:24]) == (
                    size,
                    size if pose else 300,
                )
                images.add(data)
    assert len(images) == 49
    rooms = list((ART / "rooms").glob("*.jpg"))
    assert len(rooms) == 7
    for room in rooms:
        data = room.read_bytes()
        assert data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")
        if room.stem != "proof":
            assert room.name in gallery


def test_practice_bank():
    source = (DOC / "memory/DISSERTATION_QUESTION_BANK.md").read_text(encoding="utf8")
    rows = [
        [v.strip() for v in line.split("|")[1:-1]]
        for line in source.splitlines()
        if line.startswith("| Q")
    ]
    html = (DOC / "index.html").read_text(encoding="utf8")
    assert json.JSONDecoder().raw_decode(html.split("const bank = ")[1])[0] == rows
    assert len({r[4] for r in rows}) == len({r[0] for r in rows}) >= 50
    assert all(len(r) == 6 and all(r) and r[2] in "12345" for r in rows)
    assert len({r[1] for r in rows}) >= 14
    for token in ("fetch(", "setInterval(", "localStorage", "innerHTML", "eval("):
        assert token not in html


def test_community_links():
    pages = [
        DOC / f
        for f in ("HOME.md", "GALLERY.md", "index.html", "CHARACTER_DYNAMICS.md")
    ]
    for folder, count in [
        ("research_council", 7),
        ("memory", 10),
        ("practice", 2),
        ("features", 15),
        ("launch", 3),
    ]:
        group = list((DOC / folder).rglob("*.md"))
        assert len(group) >= count
        pages.extend(group)
    for page in pages:
        body = page.read_text(encoding="utf8")
        assert "![](" not in body
        for link in re.findall(r'(?:\]\(|(?:href|src)=")([^")]+)', body):
            if not link.startswith(("https://", "#")):
                assert (page.parent / link.split("#")[0]).is_file(), (page, link)


def test_activity_and_release_boundaries():
    activities = (DOC / "practice/README.md").read_text(encoding="utf8")
    assert len(re.findall(r"^\| [^|]+ \|", activities, re.MULTILINE)) >= 10
    register = (DOC / "launch/ADOPTION.md").read_text(encoding="utf8")
    assert all(f"|0{i} {name}|" in register for i, name in enumerate(NAMES, 1))
    for part in (
        "QUESTION_TEMPLATE",
        "RESPONSE_TEMPLATE",
        "SYNTHESIS_TEMPLATE",
        "COUNCIL_PROTOCOL",
        "COUNCIL_REGISTER",
        "EXAMPLE_QUESTIONS",
    ):
        assert (DOC / f"research_council/{part}.md").is_file()
    home = (DOC / "HOME.md").read_text(encoding="utf8")
    for name in NAMES:
        assert f"features/profiles/{name.lower()}.md" in home
    assert "minority" in (DOC / "research_council/SYNTHESIS_TEMPLATE.md").read_text(
        encoding="utf8"
    )
