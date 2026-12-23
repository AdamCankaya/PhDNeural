# TCGA-BRCA snapshot recovery and independent checks

**22 December 2026 · Atlas to Sentinel · A1 review only**

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

## Reproduce the rehearsal without research data

Use the exact follow-up PR head in an isolated checkout. Record the full Git SHA, Python version, dependency set and command results. Install the [project requirements](../../docker/requirements.txt) and pytest in advance. Deny network access during the checks. Supply no credentials, shared data drives, production caches or participant inputs.

```powershell
git rev-parse HEAD
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_research_audit.py -k synthetic_backup_restore
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_inventory.py BASIL/tests/test_brca_research_audit.py BASIL/tests/test_brca_endpoint.py
```

Require the named [rehearsal](../../tests/test_brca_research_audit.py) to run and pass. It builds a fabricated STAR file, receipt, metadata and original audit parent in temporary storage. The case, file listing, dictionary set, project facets and source trust anchors are test doubles. The fixture exercises real assay parsing, selection, label derivation and audit comparison. Separate metadata restart and integrity tests exercise page handling. No test establishes GDC authenticity, institutional permission, durability of a backup service or that a protected restore has occurred.

The test holds the original digest outside both copies, copies into a new backup, verifies it, restores to another new directory and verifies it before calling `verify_audit_parent`. It rechecks source and restore after replay. An altered metadata file, additional file, missing TSV or missing audit must stop verification. [Inventory tests](../../tests/test_brca_inventory.py) also cover same-length changes, renames, hard links and malformed pins. Record any skipped control as unverified.

## Copy integrity contract

[inventory.py](../../src/data/adapters/brca/inventory.py) exposes two read-only helpers for an immutable, isolated directory. `recovery_digest(root)` computes a private SHA-256 over the canonical [snapshot encoding](../../src/data/adapters/brca/snapshot.py) of schema `brca-recovery/1` and an `entries` object. Keys are slash-separated paths relative to the root, including empty directories. Directory values are null. Regular file values are ordered pairs of byte length and lowercase SHA-256. The root name, filesystem permissions, timestamps, ownership and platform-specific streams are outside this digest. Require ordinary files on controlled storage. Reject unsafe entry names, linked, special or unreadable entries and missing audit or metadata files. Prevent writes throughout enumeration, copying and replay.

`verify_recovery_copy(root, expected)` must receive the original, independently held lowercase digest. A mismatch or any exception stops the procedure. A successful return only establishes copy fidelity against the supplied value. Digest creation does not certify snapshot completeness or origin. Neither helper authorizes access, creates a backup, validates approver identity or replaces the [source binding](../../experiments/brca/SOURCE_BINDING.md). Never take the expected value from the copy under review.

## Protected verification remains blocked

The following steps require written scope, qualified independent personnel and an approved environment. No protected action was performed in this follow-up.

1. **Investigator and custodian** record lawful use, ethics determination, permitted reviewers, approved storage, encryption and key recovery, access logs, retention, disposal, and disclosure rules against the [institutional checklist](brca_institutional_review.md). Set recovery objectives and test frequency. Budget at least the [registered capacity](brca_access_register.md) separately for the original, backup and restore, plus logs and workspace. Record actual space, durations and outcomes privately.
2. **Custodian and independent verifier** freeze writes. Establish original identity against the independently retained acquisition records, release, query, source checksums, software and endpoint pins. Reconcile the complete file and receipt set including prior failure evidence. Record the original recovery digest in a separate authenticated, versioned custody record with snapshot identity, date, verifier, tool revision and backup generation. If no historical digest exists, distinguish a newly witnessed baseline from evidence at acquisition. Stop if original provenance cannot be independently established.
3. **Storage owner** create a new encrypted, access-separated immutable backup generation. Compare the readable backup to the external pin. Restore into a fresh isolated research root with the original snapshot name under a separate checkout. Verify key recovery, read-only mounts, ACLs and denied access from synthetic runtimes. Compare the entire restored tree to the same pin before use. Preserve previous generations. Never repair a failed copy in place.
4. **Sentinel and independent reviewer** first apply the [receipt verification patch requirements](../../experiments/brca/SOURCE_BINDING.md#star-receipt-verification-patch-101-23-december-2026-utc). A pre-patch audit has a different software digest. Stop until the revised verification procedure has independent authorization. Use the reviewed, matching software in the isolated checkout with network disabled. Follow only the replay command in the [register](brca_access_register.md). Never use inventory or acquire to fill a gap. Check release 46.0, dictionary and page receipts, all primary assay checksums and gene order, unique participant and case mapping, selected aliquot ancestry, index diagnosis, exact label and first exclusion per person. Compare all private decisions, including exclusions, with independent reconstruction and [aggregate flow](brca_inventory.md). Test the unmodified consumer boundary against the independently retained parent. Verify the external pin again after replay.
5. **Sentinel** record private success or a specific discrepancy, reviewer identity, revisions, time, access scope and evidence references. On failure isolate the affected copy, preserve evidence, notify the custodian and investigate before retrying from a separately verified generation. No substitution, new source release or silent exception. Report only cleared aggregates and control dispositions. Require fresh independent verification on changes. Keep the five P0 conditions, clinical review and authorization separate.
