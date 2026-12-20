"""Render the companion ethics handout PDF from the same Markdown as the DOCX."""
import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def main():
    md = Path(__file__).resolve().parents[1] / "papers/white_paper_bio_nas_ethics_broader_impacts.md"
    doc = SimpleDocTemplate(str(md.with_suffix(".pdf")), pagesize=letter, title="Responsible adaptive biological NAS",
                            leftMargin=52, rightMargin=52, topMargin=48, bottomMargin=48)
    styles = getSampleStyleSheet()
    story = []
    rows = []
    for raw in md.read_text(encoding="utf-8").splitlines():
        line = escape(raw.strip().replace("`", ""))
        line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", line)
        if line.startswith("|"):
            if line.replace("-", "").replace("|", "").strip():
                rows.append([Paragraph(s.strip(), styles["BodyText"]) for s in line.strip("|").split("|")])
            continue
        if rows:
            table = Table(rows, colWidths=[106, 168, 222], repeatRows=1)
            table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dceae9")),
                                       ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                       ("GRID", (0, 0), (-1, -1), .25, colors.lightgrey)]))
            story.extend([table, Spacer(1, 10)])
            rows = []
        if not line:
            continue
        level = len(line) - len(line.lstrip("#"))
        style = ["BodyText", "Title", "Heading1", "Heading2"][level]
        story.append(Paragraph(line[level:].strip(" *"), styles[style]))
    doc.build(story)


if __name__ == "__main__":
    main()
