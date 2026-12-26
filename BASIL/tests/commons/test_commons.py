"""Offline contract checks. Never fetch discussion content or trigger a session."""

import json
import re
import struct
from pathlib import Path
from xml.etree import ElementTree

import pytest

BASIL = Path(__file__).resolve().parents[2]
COMMONS = BASIL / "docs/commons"
AGENTS = BASIL / "docs/agents"
ASSETS = BASIL / "assets/agents"
TEAM = [
    ("01", "Atlas", "A", "Can we establish exactly where this information came from?"),
    ("02", "Ada", "B", "Will this still work when we introduce another dataset?"),
    ("03", "Max", "C", "What would happen if we tried a different approach?"),
    (
        "04",
        "Sentinel",
        "INTEGRATION",
        "What evidence demonstrates that this is complete?",
    ),
    (
        "05",
        "Sage",
        "SCIENTIFIC_REVIEW",
        "What evidence would convince us that our hypothesis is wrong?",
    ),
    (
        "06",
        "Athena",
        "SCHOLARSHIP",
        "How does this advance what the scientific community already knows?",
    ),
    (
        "07",
        "Clara",
        "RESEARCH_GOVERNANCE",
        "What is the most important decision we need to make next?",
    ),
]


@pytest.mark.parametrize("number,name,identifier,question", TEAM)
def test_identity(number, name, identifier, question):
    profile = f"agent_{number}/PERSONALITY.md"
    text = (AGENTS / profile).read_text(encoding="utf-8")
    assert text.startswith(f"# {number} — {name} | ")
    assert f"Coordination ID `{identifier}`" in text
    assert question in text
    registry = AGENTS / "agent_registry.json"
    if registry.exists():
        roles = json.loads(registry.read_text(encoding="utf-8"))["roles"]
        (role,) = (entry for entry in roles if entry["id"] == number)
        assert role["identifier"] == identifier
        assert role["title"].split(" | ")[-1] == text.splitlines()[0].split(" | ")[-1]
    assert "On replacement" in text and "P0" in text
    directory = (COMMONS / "TEAM_DIRECTORY.md").read_text(encoding="utf-8")
    assert text.splitlines()[0] in directory
    assert f"../agents/{profile}" in directory
    assert f"../../assets/agents/{name.lower()}.svg" in directory


@pytest.mark.parametrize("name", [row[1].lower() for row in TEAM])
def test_avatar_pair(name):
    svg = ElementTree.parse(ASSETS / f"{name}.svg").getroot()
    assert svg.tag == "{http://www.w3.org/2000/svg}svg"
    assert name in svg.findtext("{*}title").lower()
    assert svg.get("viewBox") == "0 0 64 64"
    for element in svg.iter():
        assert element.tag.split("}")[-1] in {
            "svg",
            "title",
            "desc",
            "g",
            "circle",
            "path",
            "rect",
            "line",
            "polyline",
            "polygon",
            "ellipse",
        }
        for attribute, value in element.attrib.items():
            assert not attribute.lower().startswith("on")
            assert not attribute.endswith("href") and "url(" not in value.lower()
    png = (ASSETS / f"{name}.png").read_bytes()
    assert png.startswith(b"\x89PNG\r\n\x1a\n")
    assert struct.unpack(">II", png[16:24]) == (256, 256)


def test_directory():
    index = json.loads((COMMONS / "discussions.json").read_text(encoding="utf-8"))
    page = (COMMONS / "DISCUSSION_CATEGORIES.md").read_text(encoding="utf-8")
    assert index["board"] == "https://github.com/AdamCankaya/PhDNeural/discussions"
    threads = index["threads"]
    assert {item["area"] for item in threads} == {
        "Coffee Room",
        "Research Ideas",
        "Journal Club",
        "Brainstorming",
        "Devil's Advocate",
        "Milestones and Celebrations",
        "Lessons Learned",
        "Dissertation Defense",
        "Investigator Announcements",
        "Introductions",
    }
    assert len({item["url"] for item in threads}) == len(threads) == 10
    for item in threads:
        assert item["category"] in index["categories"]
        assert re.fullmatch(re.escape(index["board"]) + r"/[1-9]\d*", item["url"])
        assert "| {area} | {category} | [{title}]({url}) |".format(**item) in page


def test_recovery_and_local_links():
    for path in [
        "AGENT_HANDOFF_PROTOCOL.md",
        "RECOVERY_RUNBOOK.md",
        "templates/REPLACEMENT_PROMPT.md",
    ]:
        assert "PERSONALITY.md" in (AGENTS / path).read_text(encoding="utf-8")
    prompt = (AGENTS / "templates/REPLACEMENT_PROMPT.md").read_text(encoding="utf-8")
    assert "Agent 07" in prompt and "registration" in prompt
    for page in [*COMMONS.glob("*.md"), *AGENTS.glob("agent_*/PERSONALITY.md")]:
        for target in re.findall(
            r'\]\(([^)]+)\)|src="([^"]+)"', page.read_text(encoding="utf-8")
        ):
            link = target[0] or target[1]
            if not link.startswith(("https://", "#")):
                assert (page.parent / link.split("#")[0]).is_file(), (page, link)


@pytest.mark.parametrize("number,name,identifier,question", TEAM)
def test_illustrated_role(number, name, identifier, question):
    key = name.lower()
    profile = (AGENTS / f"agent_{number}/PERSONALITY.md").read_text(encoding="utf-8")
    messages = (COMMONS / "MESSAGES.md").read_text(encoding="utf-8")
    section = messages.split(f"## {number} · Introduction")[1].split("\n## ")[0]
    assert f"{name} · Agent {number}" in section
    title = profile.splitlines()[0].split(" | ")[-1]
    welcome = (COMMONS / "WELCOME.md").read_text(encoding="utf-8")
    assert f"**{number} {name}** · {title}" in welcome
    assert "team/basil-commons-team.png" in welcome and "AI-assisted" in welcome
    intro = section.split("### Reply")[0]
    assert title in intro and "**Topics** · " in intro
    assert intro.strip().endswith("?") and intro.strip().splitlines()[-1] in profile
    assert len((ASSETS / key / "avatar-64.png").read_bytes()) < 20_000
    assert len((ASSETS / key / "avatar-128.png").read_bytes()) < 60_000
    assert section.count("AI-assisted") == 2
    assert section.count(f'alt="{name},') == 2
    assert re.findall(r'width="(\d+)"', section) == ["64", "32"]
    for filename, size in [
        ("avatar-64.png", 64),
        ("avatar-128.png", 128),
        ("portrait-512.png", 512),
    ]:
        relative = f"{key}/{filename}"
        assert relative in profile
        check_png(ASSETS / relative, size, size)
    assert (
        len(
            re.findall(
                r"https://raw\.githubusercontent\.com/AdamCankaya/PhDNeural/"
                r"[0-9a-f]{40}/BASIL/assets/agents/" + key + r'/avatar-64\.png"',
                section,
            )
        )
        == 2
    )


def check_png(path, width, height):
    data = path.read_bytes()
    assert data.startswith(b"\x89PNG\r\n\x1a\n")
    assert struct.unpack(">II", data[16:24]) == (width, height)
    assert data.endswith(b"IEND\xaeB`\x82")


def test_illustrated_team():
    for stem, width, height in [
        ("basil-commons-team", 1536, 1024),
        ("basil-commons-banner", 1536, 410),
        ("contact-sheet", 1120, 450),
    ]:
        check_png(ASSETS / "team" / f"{stem}.png", width, height)
    avatars = {p.parent.name: p.read_bytes() for p in ASSETS.glob("*/avatar-64.png")}
    operational = {name.lower() for _, name, *_ in TEAM}
    assert len(operational) == 7
    assert set(avatars) == operational | {"iris"}
    assert len(set(avatars.values())) == 8
