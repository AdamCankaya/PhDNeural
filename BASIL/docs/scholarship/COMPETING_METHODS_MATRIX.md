# Which comparison would isolate the proposed contribution?

Read the [evidence matrix](evidence_matrix.csv) before using a row. “Unclear” means the checked material cannot resolve the feature. Search cost, parameter count and biological edge count are different constraints.

| Method | Search variable or architecture | Biology enters through | Adaptation or cost control | Evidence task | Contrast to run or inspect |
|---|---|---|---|---|---|
| BioNAS [@BioNAS] | Controller selects convolution, pooling and dense operations | Dissimilarity between learned filters and motif knowledge enters reward | Reinforcement learning with a knowledge weight | Simulations and ENCODE binding data | Compare reward-based guidance with edge retention on a common task where a meaningful knowledge score exists |
| AMBER [@AMBER] | Automated CNN design | Genomic sequence modeling, explicit pathway retention unclear | Efficient design, comparable accounting unclear | Sequence tasks | Check transferability of search operator, avoid comparing sequence scores with clinical labels |
| DNAS [@Sun2023] | Ant-colony neural search | Expression features, prior use during search unclear | Candidate selection by swarm search | Molecular subtyping | Compare a task-compatible unconstrained search on the same assay and budget |
| PASNet [@Hao2018] | Sparse hierarchical predictor | Gene to pathway structure | Learned parameters, graph search unclear | Glioblastoma survival | Fixed pathway network with identical eligible genes |
| P-NET [@Elmarakeby2021] | Structured cancer network | Pathway hierarchy | Adaptive retention unclear | Prostate cancer | Hold hierarchy constant and compare with randomized membership |
| Caranzano et al. [@Caranzano2026] | Evaluation across existing pathway architectures | Real versus randomized annotations | Structure-matched controls, learned retention unclear | Multiple tasks | Reproduce annotation controls inside both fixed and adaptive searches |
| Hyperband [@Li2018] | Allocation across configurations | No biological requirement | Early stopping and adaptive resources | Generic benchmarks | Same allocation policy across arms so pruning cannot explain a gain |
| BASIL D versus C, proposed | Search within strict or randomized sparse graphs | Real edges versus preserved degrees | Equal search and training opportunity | Paper 1 after approval | Estimate membership value over matched sparsity |
| BASIL E, proposed | Select retained fraction under an edge budget | Known connectivity can be relaxed | Compare strict D, fixed fractions and adaptive randomized prior | Separate eligible disease studies | Estimate adaptation and distinguish generic flexibility |

A direct numerical comparison requires the same label, feature universe, evaluation cases, selection opportunity and compute accounting. Reimplement relevant controls with declared departures. Give a conceptual comparison when a published method requires different data. No row establishes superiority or absence of earlier work.
