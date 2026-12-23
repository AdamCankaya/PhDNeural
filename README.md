# PhDNeural

[BASIL](BASIL/README.md) (Biologically Adaptive Search and Informed Learning) is a Computer Science dissertation project on adaptive biological constraints in neural architecture search. The two-year research window runs from Spring 2027 through Fall 2028.

[Interactive six-semester timeline](https://adamcankaya.github.io/PhDNeural/BASIL/phd_basil_timeline_dashboard.html) · [Master plan](BASIL/phd_basil_master_plan.md) · [Implementation roadmap](BASIL/docs/plans/ROADMAP.md) · [Dissertation draft](BASIL/docs/dissertation/DISSERTATION_DRAFT.md)

Current BASIL agent roles, coordination and recovery are documented in the [canonical governance guide](BASIL/docs/agents/README.md) and [investigator guide](BASIL/docs/agents/INVESTIGATOR_GUIDE.md). Role definitions do not grant research authorization.

The target is five independently trained disease models using one experimental framework. Breast cancer anchors the benchmark, followed by rheumatoid arthritis, Alzheimer’s disease, type 2 diabetes and provisional Parkinson’s disease in order of eligibility. Aging remains an auxiliary demonstration. Longitudinal modeling is optional.

The study compares classical machine learning, dense NAS, randomized sparse NAS, hard biological NAS and adaptive biological NAS. The main question is whether learning the degree of constraint improves on a fixed prior after accounting for sparsity and search cost.

## Run the engineering demonstration

Start Docker Desktop, then run the following from the repository root.

```powershell
Set-Location BASIL
docker compose up --build
```

The CPU demonstration uses small BRCA, rheumatoid arthritis and aging samples. It produces a separate [local smoke dashboard](BASIL/docker/README.md). These checks establish data and training plumbing only. For an offline timeline open [the semester HTML file](BASIL/phd_basil_timeline_dashboard.html).

Explore the [illustrated BASIL Commons directory](BASIL/docs/commons/TEAM_DIRECTORY.md) and [participation protocol](BASIL/docs/commons/INTERACTION_PROTOCOL.md). Character continuity grants no custody, research permission or posting authority.
