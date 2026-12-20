# Research manuscripts

The [six-semester schedule](../docs/plans/ROADMAP.md) targets the BRCA benchmark on 15 November 2027, adaptive search on 15 April 2028 and cross-disease evaluation on 15 August 2028. These are submission targets. Record actual outcomes in the [dissertation register](../docs/dissertation/DISSERTATION_DRAFT.md).

The [BRCA outline](BRCA_TCGA_NAS_vs_Bio-NAS_IEEE_Outline.docx) describes Paper 1. The [ethics paper](white_paper_bio_nas_ethics_broader_impacts.md) covers governance and interpretation. Edit its Markdown first. Rebuild from the repository root with python-docx, python-pptx and reportlab installed in the project environment.

~~~powershell
.\.venv\Scripts\python.exe Bio-NAS/scripts/generate_ieee_paper_outline_docx.py
.\.venv\Scripts\python.exe Bio-NAS/scripts/generate_ethics_white_paper_docx.py
.\.venv\Scripts\python.exe Bio-NAS/scripts/render_ethics_pdf.py
.\.venv\Scripts\python.exe Bio-NAS/docs/presentations/build_committee_intro.py
~~~
