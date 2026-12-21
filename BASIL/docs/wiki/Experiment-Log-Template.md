# Experiment log template

Complete one record per independent study, split, arm and seed. Store participant-level artifacts only in the permitted environment.

| Field | Record |
|---|---|
| Identification | Date, run ID, code revision, environment, hardware and operator |
| Purpose | Smoke, development, nested evaluation or locked test |
| Cohort | Adapter and dataset version, eligibility counts, assay, permissions, sites |
| Prediction | Index time, endpoint version, class counts, feature allowlist, exclusions |
| Split | Participant grouping, overlap checks, fold ID, split hash, transformer hash |
| Method | A–E, fixed baseline or ablation, prior release, edge counts and realized retention |
| Budget | Seed, trial and time limits, realized cost, failures, optimizer and stopping rule |
| Evidence | Metric, direction, confidence interval, paired contrast, calibration and subgroup eligibility |
| Reproduction | Manifest, permitted output path, deviations and decision record |

Report clinical claims only after the approved evaluation. Log each final test access. A missing test result in a development run is expected.
