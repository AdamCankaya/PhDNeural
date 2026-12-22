"""Generate the self-contained semester timeline and accessible master plan."""
from __future__ import annotations

import json
from collections import defaultdict
from html import escape
from pathlib import Path

from phd_parser import load_tasks, parse_plan_metadata

ROOT = Path(__file__).resolve().parents[1]


def load_issue_map():
    """Keep the published links reproducible without a local GitHub login."""
    path = ROOT / ".basil_open_issues.json"
    return json.loads(path.read_text(encoding="utf-8"))


def render_agent_overview():
    """Render the static, public-safe role overview from the canonical registry."""
    path = ROOT / "docs/agents/agent_registry.json"
    if not path.exists():
        return ""
    registry = json.loads(path.read_text(encoding="utf-8"))
    cards = []
    for role in registry.get("roles", []):
        charter = escape("https://github.com/AdamCankaya/PhDNeural/blob/main/" + role["charter"], quote=True)
        divisions = ", ".join(escape(value) for value in role.get("divisions", []))
        evidence = (' <a href="https://github.com/AdamCankaya/PhDNeural/pull/532">Record #532</a>'
                    if role.get("registration_evidence") else "")
        cards.append(
            f'<div class="agent-card"><h3>{escape(role["title"])}</h3>'
            f'<p>{escape(role["summary"])}</p><p><b>Division</b> {divisions}</p>'
            f'<p><b>Coordination</b> {escape(role["identifier"])}</p>'
            f'<p><b>Registration</b> {escape(role["registration"])}{evidence}</p>'
            f'<a href="{charter}">Role charter</a></div>')
    return '<section class="agents" id="agents"><h2>Permanent BASIL roles</h2><p>04 leads engineering (Stream A). 07 coordinates research authorization (Stream B). Registration describes a documentation snapshot. It grants no research permission.</p><p><a href="https://github.com/AdamCankaya/PhDNeural/blob/main/BASIL/docs/agents/INVESTIGATOR_GUIDE.md">Investigator guide</a> · <a href="https://github.com/AdamCankaya/PhDNeural/blob/main/BASIL/docs/agents/WORKSTREAMS.md">Workstreams</a></p><div class="agent-grid">' + "".join(cards) + "</div></section>"


def render(detailed=False):
    tasks = load_tasks()
    _, objective = parse_plan_metadata(ROOT / "phd_basil_master_plan.md")
    links = load_issue_map()
    terms = defaultdict(list)
    for task in tasks:
        terms[task.quarter_title].append(task)
    nav, sections = [], []
    for i, (name, items) in enumerate(terms.items(), 1):
        first = items[0]
        season = first.quarter_label.split(" ", 1)[1]
        code, _, title = name.partition(" · ")
        nav.append(f'<a href="#s{i}"><span>{escape(code)}</span>{escape(season)}</a>')
        if i in (1, 4):
            sections.append(f'<h2>Year {first.year} <span>{escape(first.year_title)}</span></h2>')
        rows = []
        for item in items:
            number = links.get(item.task_id)
            ref = (f'<a class="issue" href="https://github.com/AdamCankaya/PhDNeural/issues/{number}">'
                   f'#{number}</a>') if number else ""
            *requirements, outcome = item.requirements()
            outcome = outcome.removeprefix("Deliverable — ")
            details = "".join(f"<p>{escape(req)}</p>" for req in requirements)
            rows.append(f'''<div class="task">
<label><input type="checkbox" data-key="{escape(item.task_id)}"> {escape(item.step_title)}</label>{ref}
<details{" open" if detailed else ""}><summary>{escape(item.summary())}</summary>{details}</details>
<p class="out"><b>Deliverable</b> {escape(outcome)}</p></div>''')
        sections.append(f'''<article id="s{i}">
<header><span class="num">{escape(code)}</span><span>{escape(season)}</span><small>0 / {len(items)}</small></header>
<h3>{escape(title)}</h3><p class="goal">{escape(first.goal)}</p>
{"".join(rows)}</article>''')
    template = (ROOT / "scripts/semester_timeline.html").read_text(encoding="utf-8")
    page = template.replace("{{objective}}", escape(objective)).replace("{{nav}}", "\n".join(nav))
    page = page.replace("{{sections}}", "\n".join(sections))
    page = page.replace("{{agents}}", render_agent_overview())
    if detailed:
        return (page.replace("Semester timeline", "Master plan")
                .replace('href="phd_basil_master_plan.html">Master plan',
                         'href="phd_basil_timeline_dashboard.html">Timeline')
                .replace('class="cards"', 'class="cards full"'))
    return page


def main():
    (ROOT / "phd_basil_master_plan.html").write_text(
        render(detailed=True), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
