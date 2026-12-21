# Research manuscripts

The [six-semester schedule](../docs/plans/ROADMAP.md) targets the BRCA benchmark on 15 November 2027, adaptive search on 15 April 2028 and cross-disease evaluation on 15 August 2028. These are submission targets. Record actual outcomes in the [dissertation register](../docs/dissertation/DISSERTATION_DRAFT.md).

Start with the [Paper 1 manuscript](PAPER_1_BRCA.md), its [BibTeX references](PAPER_1_REFERENCES.bib) and the [April Research Preview plan](../docs/plans/RESEARCH_PREVIEW_2027-04-30.md). The manuscript contains proposed methods and space for verified results. Edit the Markdown directly. The [IEEE outline](BRCA_TCGA_NAS_vs_BASIL_IEEE_Outline.docx) is generated separately.

The [ethics paper](white_paper_basil_ethics_broader_impacts.md) covers governance and interpretation. Edit its Markdown first. Rebuild the outline, ethics exports and presentations from the repository root with python-docx, python-pptx and reportlab installed in the project environment.

~~~powershell
.\.venv\Scripts\python.exe BASIL/scripts/generate_ieee_paper_outline_docx.py
.\.venv\Scripts\python.exe BASIL/scripts/generate_ethics_white_paper_docx.py
.\.venv\Scripts\python.exe BASIL/scripts/render_ethics_pdf.py
.\.venv\Scripts\python.exe BASIL/docs/presentations/build_committee_intro.py
~~~
