# PhDNeural

[Bio-NAS](Bio-NAS/README.md) is the working name for a Computer Science dissertation on adaptive biological constraints in neural architecture search. The two-year research window runs from Spring 2027 through Fall 2028.

[Interactive six-semester timeline](https://adamcankaya.github.io/PhDNeural/Bio-NAS/phd_bio-nas_timeline_dashboard.html) · [Master plan](Bio-NAS/phd_bio-nas_master_plan.md) · [Implementation roadmap](Bio-NAS/docs/plans/ROADMAP.md) · [Dissertation draft](Bio-NAS/docs/dissertation/DISSERTATION_DRAFT.md)

The target is five independently trained disease models using one experimental framework. Breast cancer anchors the benchmark, followed by rheumatoid arthritis, Alzheimer’s disease, type 2 diabetes and provisional Parkinson’s disease in order of eligibility. Aging remains an auxiliary demonstration. Longitudinal modeling is optional.

The study compares classical machine learning, dense NAS, randomized sparse NAS, hard biological NAS and adaptive biological NAS. The main question is whether learning the degree of constraint improves on a fixed prior after accounting for sparsity and search cost.

## Run the engineering demonstration

Start Docker Desktop, then run the following from the repository root.

```powershell
Set-Location Bio-NAS
docker compose up --build
```

The CPU demonstration uses small BRCA, rheumatoid arthritis and aging samples. It produces a separate [local smoke dashboard](Bio-NAS/docker/README.md). These checks establish data and training plumbing only. For an offline timeline open [the semester HTML file](Bio-NAS/phd_bio-nas_timeline_dashboard.html).
