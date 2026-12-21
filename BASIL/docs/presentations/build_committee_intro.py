"""Generate FAU-branded BASIL thesis committee intro slides."""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

# FAU Visual Standards (primary identity colors)
FAU_BLUE = RGBColor(0x00, 0x33, 0x66)
FAU_RED = RGBColor(0xCC, 0x00, 0x00)
FAU_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
FAU_SILVER = RGBColor(0xA7, 0xA9, 0xAC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
NEAR_WHITE = RGBColor(0xF7, 0xF8, 0xFA)
DARK_TEXT = RGBColor(0x1A, 0x1A, 0x1A)
MUTED = RGBColor(0x4A, 0x55, 0x66)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
OUT = Path(__file__).with_name("BASIL_Thesis_Committee_Intro.pptx")


def _set_run_font(run, *, size_pt: float, bold: bool = False, color: RGBColor = DARK_TEXT, name: str = "Calibri"):
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = name


def _add_textbox(slide, left, top, width, height, text, *, size=18, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font="Calibri"):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    try:
        tf._txBody.get_or_add_bodyPr().set(qn("a:anchor"), {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr", MSO_ANCHOR.BOTTOM: "b"}[anchor])
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    _set_run_font(run, size_pt=size, bold=bold, color=color, name=font)
    return box


def _add_bullets(slide, left, top, width, height, items, *, size=16, color=DARK_TEXT, bold_first=False):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.level = 0
        p.space_after = Pt(10)
        p.space_before = Pt(2)
        run = p.add_run()
        run.text = f"•  {item}"
        _set_run_font(run, size_pt=size, bold=(bold_first and i == 0), color=color)
    return box


def _chrome(slide, title: str, subtitle: str | None = None, *, dark_title=False):
    """FAU header bar + red accent + footer."""
    # Top blue bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = FAU_BLUE
    bar.line.fill.background()

    # Red accent under header
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(0.95), SLIDE_W, Inches(0.08))
    accent.fill.solid()
    accent.fill.fore_color.rgb = FAU_RED
    accent.line.fill.background()

    # Left red rail
    rail = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.03), Inches(0.12), SLIDE_H - Inches(1.03))
    rail.fill.solid()
    rail.fill.fore_color.rgb = FAU_RED
    rail.line.fill.background()

    # Footer
    foot = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, SLIDE_H - Inches(0.42), SLIDE_W, Inches(0.42))
    foot.fill.solid()
    foot.fill.fore_color.rgb = FAU_BLUE
    foot.line.fill.background()

    _add_textbox(
        slide,
        Inches(0.35),
        Inches(0.18),
        Inches(12.5),
        Inches(0.55),
        title,
        size=26,
        bold=True,
        color=WHITE,
        anchor=MSO_ANCHOR.MIDDLE,
    )
    if subtitle:
        _add_textbox(
            slide,
            Inches(0.35),
            Inches(0.58),
            Inches(12.5),
            Inches(0.32),
            subtitle,
            size=12,
            color=FAU_GRAY,
        )

    _add_textbox(
        slide,
        Inches(0.35),
        SLIDE_H - Inches(0.38),
        Inches(8.5),
        Inches(0.32),
        "Adam Cankaya  ·  Florida Atlantic University  ·  College of Engineering and Computer Science",
        size=10,
        color=WHITE,
        anchor=MSO_ANCHOR.MIDDLE,
    )
    _add_textbox(
        slide,
        Inches(9.2),
        SLIDE_H - Inches(0.38),
        Inches(3.8),
        Inches(0.32),
        "acankaya2017@fau.edu",
        size=10,
        color=FAU_GRAY,
        align=PP_ALIGN.RIGHT,
        anchor=MSO_ANCHOR.MIDDLE,
    )


def _set_notes(slide, script: str):
    notes = slide.notes_slide
    tf = notes.notes_text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = script.strip()
    run.font.size = Pt(12)
    run.font.name = "Calibri"


def _bg(slide, color=NEAR_WHITE):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _card(slide, left, top, width, height, fill=WHITE):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = FAU_GRAY
    shape.line.width = Pt(1)
    try:
        shape.adjustments[0] = 0.08
    except Exception:
        pass
    return shape


# Title, focus, three discussion points and speaker notes.
SECTIONS = [
    ("Adaptive biological constraints for neural architecture search",
     "Computer Science dissertation proposal   /   Spring 2027 to Fall 2028",
     [("Question", "How much curated pathway structure should a search algorithm retain?"),
      ("Contribution", "Learn constraint strength under an explicit edge budget and a common compute limit."),
      ("Evidence", "Train five disease models independently and quantify uncertainty across controlled comparisons.")],
     "BASIL stands for Biologically Adaptive Search and Informed Learning. The study is designed to support negative as well as positive results."),
    ("What would count as biological evidence?", "A dense comparison alone confounds prior membership and sparsity.",
     [("Structure", "Match the number of edges, layer dimensions and degree distributions across sparse controls."),
      ("Search effort", "Give neural arms equal resource ceilings. Charge all proposals and failures to the same ledger."),
      ("Interpretation", "Check attribution stability against randomized controls and independent evidence.")],
     "The 2026 sparsity benchmark motivates this design. Compare the approach to BioNAS, AMBER and P-NET before claiming novelty."),
    ("Five experimental tracks", "Apply the same evaluation rules separately within each disease.",
     [("A and B", "Classical models establish a practical reference. Dense NAS measures unconstrained neural search."),
      ("C and D", "Compare degree-matched random sparse NAS with hard biological NAS to test pathway membership."),
      ("E", "Adaptive biological NAS selects how much of the prior to retain. Compare it with D and an adaptive randomized control.")],
     "Include fixed dense and fixed biological networks to measure what search itself contributes."),
    ("How the adaptive search works", "Keep the edge budget fixed as connectivity changes.",
     [("Represent", "Version the annotation map and count overlap between each candidate graph and the curated prior."),
      ("Adapt", "Explore feasible retention levels, then direct remaining trials using only inner validation results."),
      ("Falsify", "Test boundary graphs, shuffled priors and fixed retention levels. Report the cost of selecting a mask.")],
     "Degree-preserving rewiring may not reach every requested overlap. Log actual retention and any infeasible bins."),
    ("Five independent disease studies", "One framework with separate fitted models, search histories and test partitions.",
     [("Anchor", "Start with breast cancer. Establish a leakage-safe static endpoint before adding modalities."),
      ("Replication", "Audit rheumatoid arthritis, Alzheimer’s disease and type 2 diabetes for eligibility and access."),
      ("Fifth study", "Parkinson’s disease is provisional. Epigenetic aging remains auxiliary. A two- or three-study minimum needs committee approval.")],
     "The five studies are a target. Do not count smoke data or multiple assays from a single disease as additional studies."),
    ("Evidence before expansion", "The current demonstrations verify engineering behavior.",
     [("Data", "The 2026 BRCA query returned seven candidate cases and zero eligible longitudinal pairs. Temporal modeling is optional."),
      ("Safety", "Exclude future outcomes and synthetic labels. Group participants before fitting transformations."),
      ("Evaluation", "Use matched folds, nested selection and paired uncertainty. Expand after valid comparisons regardless of the winner.")],
     "Site, tissue and missing-modality controls are essential. Different disease endpoints do not share a universal metric."),
    ("Year 1   /   2027", "Establish valid baselines, then test the proposed algorithm.",
     [("S1   Spring", "Verify cohorts and patient splits. Deliver a baseline, endpoint cards and the research protocol by 15 May."),
      ("S2   Summer", "Benchmark A through D on BRCA. Freeze the comparison budget and draft Paper 1 by 15 August."),
      ("S3   Fall", "Develop E and replicate on a second disease. Submit Paper 1 on biology versus sparsity by 15 November.")],
     "The committee reviews access and contingency plans by 31 October 2027. All submission dates are targets."),
    ("Year 2   /   2028", "Lock scope, evaluate frozen models and defend the dissertation.",
     [("S4   Spring", "Target five trained disease models. Confirm scope by 31 March and submit Paper 2 on adaptive search by 15 April."),
      ("S5   Summer", "Complete the locked evaluation, uncertainty analysis and cross-disease Paper 3 submission by 15 August."),
      ("S6   Fall", "Circulate the committee draft by 15 September. Target defense on 15 November and deposit on 10 December.")],
     "Confirm graduate school deadlines separately. Peer review and publication timing are not guaranteed."),
    ("Committee decisions", "Keep the algorithm and valid controls central to the dissertation.",
     [("Scope", "Approve the five-study target, the Parkinson’s feasibility review and a written exception process."),
      ("Evidence", "Agree on endpoint precision, minimum useful effects, comparison budgets and the final evaluation rule."),
      ("Delivery", "Review three planned submissions and a reproducible software release. Confirm defense and deposit deadlines.")],
     "Cut optional infrastructure and temporal extensions before reducing methodological rigor."),
]


def build(short=False):
    prs = Presentation()
    prs.slide_width, prs.slide_height = SLIDE_W, SLIDE_H
    for idx, (title, subtitle, points, notes) in enumerate(SECTIONS):
        if short and idx in (1, 3, 5):
            continue
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        _bg(slide)
        _chrome(slide, title, subtitle)
        for row, (heading, detail) in enumerate(points):
            y = 1.36 + row * 1.84
            _card(slide, Inches(.55), Inches(y), Inches(12.23), Inches(1.56))
            _add_textbox(slide, Inches(.82), Inches(y+.22), Inches(2.46), Inches(1.05),
                         heading, size=19, bold=True, color=FAU_BLUE, anchor=MSO_ANCHOR.MIDDLE)
            _add_textbox(slide, Inches(3.4), Inches(y+.13), Inches(9.05), Inches(1.28),
                         detail, size=18, anchor=MSO_ANCHOR.MIDDLE)
        _set_notes(slide, notes)
    out = OUT.with_name(OUT.stem + "_Short.pptx") if short else OUT
    prs.save(out)


if __name__ == "__main__":
    build()
    build(short=True)
