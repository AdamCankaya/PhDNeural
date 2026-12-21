# A1–A2 handoff · 21 December 2026

**CONDITIONAL GO for the retrospective question. Access for the source audit is verified. Research partitioning, fitting and release are blocked.** No PR or audit result grants these permissions.

[Endpoint v1.0.0](endpoint.schema.json) · [Schema](endpoint.validation.schema.json) · [Provenance v1.0.0](provenance.json) · [Card](endpoint.md) · [Comparison](feasibility.md) · [Acquisition](../../docs/data/brca_access_register.md) · [P0 coordination](https://github.com/AdamCankaya/PhDNeural/issues/520)

## Change record

**Review package, 21 December 2026.** Read the [A1 acceptance report](../../docs/data/brca_A1_acceptance.md), [clinical decision table](A2_SCIENTIFIC_REVIEW.md), [analysis plan](STATISTICAL_ANALYSIS_PLAN.md) and [institutional checklist](../../docs/data/brca_institutional_review.md) together. All formal approvals remain pending.

At 496d097, the [source and fixture checks and M1 proposal](SOURCE_BINDING.md) add independently verifiable parent interfaces without changing the original endpoint or provenance pins. [Agent C](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7922748859) and [Integration](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7922804311) acknowledged this revision. The historical findings below describe the specified earlier revisions. Check [the coordination thread](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7922725582) for current consumer verification before any reliance.

The provisional v0.1 ordered stage assumption is superseded by v1.0.0 at 2ba8906. The new P0 source contract is a separate required companion. No endpoint JSON fields, class semantics or B-to-C payload keys changed after that revision. Legacy snapshots and demonstrations without the new evidence cannot be promoted. The [A2 schema](endpoint.validation.schema.json) is a closed Draft 2020-12 policy lock. Validate every property and exact value with validate_contract. Changing the policy requires a reviewed amendment, new version and acceptance tests.

## Trusted origin and scope

- Use the pinned [source policy](../../src/data/adapters/brca/provenance.py) from a reviewed revision. Independent open GDC queries with 250 and 200 records per page returned identical ordered case and file projections, dictionary set and facet totals. The approved source fingerprint covers the canonical serialization of the ordered case list followed by the file list, including nested records, UUIDs, project, workflow, size and GDC MD5. The JSON encoding is defined in provenance.json. The gene-axis fingerprint uses ordered raw gene identifiers joined by LF without a trailing newline. These public dataset checksums contain no row-level evidence.
- Only the complete private audit replay verifies source membership. It verifies queries, page receipts, the pinned data release and projection, dictionaries, STAR file bytes and axes. It rederives eligible cases, matches each label to the original primary diagnosis, and compares the complete archived evidence including selected members, labels, measurement digests and parent references. A flag, user-selected path, standalone checksum or equality of two supplied objects is insufficient. The anchor establishes consistency with the audited release. It does not authenticate a caller, confer permission or establish institutional sign-off.
- The private audit evidence contains lineage for the real-patient dataset and each eligible person. Its source_record_fields are listed in provenance.json. Case, diagnosis, file metadata, original GDC MD5, local expression SHA-256, assay receipt and endpoint fingerprints bind the record. The original clinical N mapping is the sole label source. No imputation, generated outcome or outcome from RNA is permitted. Every excluded case has a separate first-failure record. The split version is null because no split exists. Require zero synthetic records, no fallback, the exact source and an explicit feasibility-only purpose. A new data release or unknown fingerprint stops this audit until independently checked.
- Keep the audit in the private research environment. Any record-level membership, receipt, digest or manifest stays there. Integration must independently verify storage identities, permissions, mounts, trusted execution and authorization for the exact run. B must fail closed until it can verify origin and parent membership against that authority. Do not accept a purported approval string. Shared runtime, CI, reporting and export gates remain with Integration.

## Cross-track compatibility checks

[Integration review](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904788830) identified two differences. The following clarifies v1.0.0 without changing any archived bytes or approved permissions.

1. **Timing.** B at cb33b9a requires three observed times satisfying `collected <= available <= index`. The curated GDC fields cannot establish this ordering. The diagnosis clock is the origin for offsets. The retrospective assessment is at assay readout, whose date is unavailable. The primary specimen procurement and processing-center receipt offsets can each be absent. Keep the dated loader strict. For this endpoint B needs a separate reviewed projection of replay-verified A eligibility, preserving missing offsets as unknown, flagging uncertainty and comparing selected case, sample, aliquot and file membership against the private decisions. Never invent zeroes, use receipt for procurement or availability, or reselect by date. Block on mismatch. If review requires known procurement, repeat feasibility and amend the version before use.
2. **Endpoint identity.** Recomputed on the same validated specification, the shared `provenance.json` field `endpoint_sha256` begins `445bd88a`. C at 1de6ab0 uses a compact local policy digest beginning `6dedba8f` with separators `(",", ":")` and no LF. Retain that check locally. For cross-track lineage use the full A digest, recomputed after validating the specification with the following encoding. Do not compare prefixes, accept either digest interchangeably or hash the formatted file bytes.

```python
import hashlib
import json

encoded = json.dumps(spec, sort_keys=True, ensure_ascii=True, allow_nan=False)
digest = hashlib.sha256((encoded + "\n").encode("utf-8")).hexdigest()
if digest != provenance["endpoint_sha256"]:
    raise ValueError("shared endpoint identity mismatch")
```

Integration should reject missing lineage, an exchanged digest or a substituted timestamp and require the approved source replay to agree exactly. Both consumer implementations and joint verification are pending.

## Agent B

Read the [dictionary](../../docs/data/brca_dictionary.md) and [feature register](../../docs/data/brca_feature_register.md). Use one case UUID per row, exact associated aliquot within case, and the selected sample and file UUIDs from the verified decision. Primary tumor only. Missing procurement remains unknown. A positive receipt offset cannot be used to order surgery. Use the exact 7th-edition N mapping. Exclude NX and unlisted codes. The provisional raw array has 401 people by 60,660 ordered gene TPM values, float64. Preserve version suffixes. No clinical features or identifiers. Only training patients fit transformations.

After explicit freeze, apply the reviewed reservation policy once. Expected per-class test counts are 39 and 42. Development has 153 and 167, supporting five grouped folds. Recalculate support if the review changes any exclusions. B retains the partition, transformation and cache contracts and must carry trusted source, label and measurement lineage through each derivative. The December 2026 audit created no partitions.

## Agent C

Use Unicode labels in the order pN0, pN1-3. The second column is positive including N1mi. At probability ≥0.50 call positive. The [card](endpoint.md) defines AUROC, secondary measures, paired confidence intervals, handling of undefined draws and direction. One development prediction per participant, model and seed. Seeds share participants. Do not treat fold variability or conditional intervals as evidence of transportability. Validate every parent before use, keep synthetic provenance on every derivative and deny all research use until an independently authorized gate exists.

## Synthetic development boundary

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

The [two fabricated rows](synthetic.json) are unchanged for compatibility. Their mandatory metadata is fixture_policy in provenance.json. The two form a single logical fixture. Never use the array by itself. Verify the complete independently authored example with verify_fixture before projection, retain its warning on every display and derivative and reject mixed or altered examples. Its small dimensions test field semantics only. It is ineligible for partition feasibility or clinical evidence. No patient-derived fixture generation is authorized.

Keep tests and demos in an isolated environment without research storage. Keep the acquisition environment free of fixture inputs and demo paths. Source-level checks do not prove host separation. Integration must enforce and test bidirectional access denial and record independent P0 acceptance before any benchmark.

## Required decisions

[Integration's independent fixture check](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904715106) confirmed rejection of altered inputs by A at b2cdd18. B at cb33b9a and C at 1de6ab0 lacked the complete verified parent chain. B must verify before projection. C must check inherited evidence through export. Each must acknowledge the [companion contract](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904645376) before reliance. This check used fabricated data only.

1. Pathology review of pN0 variants, micrometastases, treatment timing, missing procurement and eligibility of unknown preservation. Resolve whether site and workflow sensitivity are adequate.
2. Investigator confirmation of institutional use, storage and dissemination conditions. Review missingness, class allocation and metric assumptions, then freeze the endpoint and partition policy for the exact snapshot.
3. B, C and Integration verify compatibility, enforce contamination rejection across the lifecycle, independently replay the source and synthetic tests in their respective isolated environments and document authorization. Continue synthetic engineering only until all gates pass.
