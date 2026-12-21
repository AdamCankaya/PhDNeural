"""Generate IEEE-style outline DOCX for BRCA TCGA NAS vs Bio-NAS paper."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


def set_run_font(run, name="Times New Roman", size=10, bold=False, italic=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic


def style_paragraph(p, space_before=0, space_after=6, line_spacing=1.08, align=None):
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    if align is not None:
        p.alignment = align


def add_centered(doc, text, size=10, bold=False, italic=False, space_before=0, space_after=6):
    p = doc.add_paragraph()
    style_paragraph(
        p, space_before=space_before, space_after=space_after, align=WD_ALIGN_PARAGRAPH.CENTER
    )
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic)
    return p


def add_body(doc, text, size=10, italic=False, space_before=0, space_after=6, indent=False):
    p = doc.add_paragraph()
    style_paragraph(p, space_before=space_before, space_after=space_after)
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.2)
    run = p.add_run(text)
    set_run_font(run, size=size, italic=italic)
    return p


def add_heading_ieee(doc, text, level=1):
    p = doc.add_paragraph()
    if level == 1:
        style_paragraph(p, space_before=12, space_after=6, align=WD_ALIGN_PARAGRAPH.CENTER)
        run = p.add_run(text.upper())
        set_run_font(run, size=10, bold=True)
    elif level == 2:
        style_paragraph(p, space_before=10, space_after=4)
        run = p.add_run(text)
        set_run_font(run, size=10, bold=True)
    elif level == 3:
        style_paragraph(p, space_before=8, space_after=3)
        run = p.add_run(text)
        set_run_font(run, size=10, bold=True, italic=True)
    else:
        style_paragraph(p, space_before=6, space_after=3)
        run = p.add_run(text)
        set_run_font(run, size=10, italic=True)
    return p


def add_bullet(doc, text, level=0):
    p = doc.add_paragraph(style="List Bullet")
    p.clear()
    style_paragraph(p, space_before=0, space_after=2)
    p.paragraph_format.left_indent = Inches(0.25 + 0.2 * level)
    run = p.add_run(text)
    set_run_font(run, size=10)
    return p


def add_note(doc, text):
    return add_body(doc, text, size=9, italic=True, space_after=8)


def build_document(out_path: Path) -> None:
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(1.0)

    add_centered(doc, "Do Biological Priors Improve Neural Architecture Search Beyond Sparsity?", size=15, bold=True)
    add_centered(doc, "A matched benchmark on TCGA breast cancer", size=12)
    add_centered(doc, "Adam Cankaya  |  Florida Atlantic University", size=10)
    add_note(doc, "Paper 1 outline. Internal draft 15 August 2027. Target submission 15 November 2027. All analyses are proposed.")

    for title, points in SECTIONS:
        add_heading_ieee(doc, title)
        for point in points:
            add_bullet(doc, point)
    doc.save(out_path)


SECTIONS = [
    ("Abstract and index terms", [
        "State the pathology endpoint, eligible participant count, model families and primary contrast. Insert paired development results only after analysis.",
        "Index terms: architecture search, biological priors, pathway networks, sparsity, breast cancer, reproducibility.",
    ]),
    ("I. Introduction", [
        "Explain why comparing dense and curated networks alone cannot identify the contribution of pathway membership.",
        "Ask whether a hard prior improves on equally sparse randomized connectivity under matched search resources. Predefine the meaningful effect margin.",
        "Distinguish the benchmark in Paper 1 from the adaptive algorithm in Paper 2 and the cross-disease evaluation in Paper 3.",
    ]),
    ("II. Related work", [
        "Compare BioNAS (2019), AMBER (2021) and P-NET (2021) by task, graph representation, optimized variables and evaluation.",
        "Discuss the 2026 randomized-prior benchmark (doi:10.1093/bib/bbag425). Explain what search-effort matching and sample-efficiency analysis add.",
    ]),
    ("III. Cohort and endpoint", [
        "Provide a flow diagram from TCGA-BRCA access through patient deduplication, baseline assay availability, stage verification and exclusions.",
        "Document the chosen pathology definition and index time. Distinguish tissue type, stage and prognosis. Do not use post-index follow-up or synthetic labels.",
        "Report site, batch, tissue and subgroup distributions. Treat repeat assays and optional additional modalities separately.",
    ]),
    ("IV. Experimental design", [
        "A uses classical linear and tree models. B searches dense networks. Include a fixed MLP and a fixed pathway network to isolate search gains.",
        "C searches networks with matched random sparse connectivity. D searches under hard biological constraints. Specify the pathway release and gene identifier mapping.",
        "Preserve edge counts and degree distributions. Report overlap, coverage and the number of independent rewiring replicates.",
        "Track E learns biological retention under a fixed edge budget. Reserve its full validation and adaptive randomized control for the methods paper.",
    ]),
    ("V. Estimation and reproducibility", [
        "Group participants and fit all transformations in training folds. Use nested development estimates for this paper. The cross-disease test remains untouched.",
        "Record resource ceilings, completed and failed trials, seeds, memory, device, search cost and time to reach common validation thresholds.",
        "Estimate D minus C using paired predictions and participant-level uncertainty. Specify secondary comparisons and multiplicity handling.",
        "Report discrimination, calibration, learning curves, subgroup precision and stability of attributions under perturbations.",
    ]),
    ("VI. Planned tables and figures", [
        "Table I. Eligibility, class counts, exclusions, assay overlap and feature coverage.",
        "Table II. Active parameters, graph invariants and realized resource use by arm.",
        "Table III. Paired effect estimates, intervals, calibration and fixed-model ablations.",
        "Figure 1. Participant flow, grouping and validation boundaries. Figure 2. Biological and randomized masks. Figure 3. Utility versus sample size and compute.",
    ]),
    ("VII. Discussion and limitations", [
        "Address imperfect annotations, tissue and site confounding, search variance and uncertainty. Report null or unfavorable results.",
        "Avoid clinical benefit or mechanistic claims based on retrospective classification or attribution alone. Document access restrictions and approved artifact release.",
    ]),
    ("VIII. Publication sequence", [
        "S1–S3, Spring to Fall 2027. Protocol, BRCA comparison and Paper 1 submission by 15 November 2027.",
        "S4, Spring 2028. Target Paper 2 on adaptive biological constraints by 15 April 2028.",
        "S5, Summer 2028. Target Paper 3 on independent disease studies by 15 August 2028.",
        "S6, Fall 2028. Dissertation defense and deposit. Record actual publication dates separately.",
    ]),
]


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    name = "BRCA_TCGA_NAS_vs_Bio-NAS_IEEE_Outline.docx"
    build_document(root / "papers" / name)
    (root / "docs/papers" / name).write_bytes((root / "papers" / name).read_bytes())


if __name__ == "__main__":
    main()
