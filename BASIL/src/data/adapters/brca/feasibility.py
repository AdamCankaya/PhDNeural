"""Outcome-blind specimen selection and descriptive feasibility only."""
from collections import Counter, defaultdict
from math import ceil, sqrt

from .assay import primary, uuid
from .endpoint import SPEC, nodal_label

STAGE = {
    "I": ("Stage I", "Stage IA", "Stage IB"),
    "II": ("Stage II", "Stage IIA", "Stage IIB"),
    "III": ("Stage III", "Stage IIIA", "Stage IIIB", "Stage IIIC"),
    "IV": ("Stage IV",),
}
BREAST = {
    "Breast, NOS", "Overlapping lesion of breast", "Upper-inner quadrant of breast",
    "Lower-inner quadrant of breast", "Upper-outer quadrant of breast",
    "Lower-outer quadrant of breast", "Central portion of breast", "Nipple",
    "Axillary tail of breast",
}


def specimen_order(row):
    _, sample, aliquot, file = row
    return sample["sample_id"], aliquot["aliquot_id"], file["file_id"]


def select(linked):
    grouped = defaultdict(list)
    for row in linked:
        case, sample, _, _ = row
        if primary(sample) and sample.get("preservation_method") in SPEC["specimen_selection"]["preservation"]:
            grouped[case["case_id"]].append(row)
    return {key: min(group, key=specimen_order) for key, group in grouped.items()}


def valid_time(sample, diagnosis):
    """Conservative v1 screen. A negative offset is out of scope, not necessarily impossible."""
    procurement = sample.get("days_to_sample_procurement")
    receipt = sample.get("days_to_collection")
    starts = [t.get("days_to_treatment_start") for t in diagnosis.get("treatments", [])]
    for value in [procurement, receipt, *starts]:
        if value is not None and type(value) is not int:
            return False
    if any(day is not None and day < 0 for day in (receipt, procurement)):
        return False
    # Quarantine pre-index therapy even if the recorded prior-treatment flag is No.
    if any(day is not None and day < 0 for day in starts):
        return False
    if procurement is not None:
        if receipt is not None and receipt < procurement:
            return False
        if any(start is not None and start < procurement for start in starts):
            return False
    return True


def index_diagnosis(case):
    primaries = [d for d in case.get("diagnoses", [])
                 if d.get("diagnosis_is_primary_disease") is True]
    if len(primaries) != 1:
        return None
    dx = primaries[0]
    day = dx.get("days_to_diagnosis")
    if (case.get("index_date") != "Diagnosis" or type(day) is not int or day != 0
            or dx.get("classification_of_tumor") != "primary"
            or dx.get("tissue_or_organ_of_origin") not in BREAST
            or not (dx.get("morphology") or "").endswith("/3")):
        return None
    uuid(dx["diagnosis_id"])
    return dx


def candidates(dx):
    edition = dx.get("ajcc_staging_system_edition")
    n = dx.get("ajcc_pathologic_n")
    broad = next((k for k, v in STAGE.items() if dx.get("ajcc_pathologic_stage") in v), None)
    if edition in ("6th", "7th"):
        if broad:
            yield "stage67", broad
        if n in SPEC["label_mapping"]:
            yield "nodal67", SPEC["label_mapping"][n]
    if edition == "7th":
        if broad:
            yield "stage7", broad
        if n in SPEC["label_mapping"]:
            yield "nodal7", nodal_label(n, edition)


def follow_up_screen(diagnosis, demographic, horizon=1825):
    """Audit ascertainment only. No outcome is used to filter the nodal cohort."""
    status = demographic.get("vital_status")
    death = demographic.get("days_to_death")
    follow_up = diagnosis.get("days_to_last_follow_up")
    if status == "Dead" and type(death) is int and death > 0:
        return "death_by_horizon" if death <= horizon else "observed_beyond"
    if status == "Alive" and death is None and type(follow_up) is int and follow_up >= horizon:
        return "observed_beyond"
    return "unresolved"


def flow(cases, linked):
    """Disjoint first-failure reasons. Keep every returned object private."""
    selected = select(linked)
    counts = Counter()
    classes = defaultdict(Counter)
    sites = defaultdict(Counter)
    flags = Counter()
    ascertainment = Counter()
    decisions = []
    for case in cases:
        key = case["case_id"]
        record = {"case_id": key}
        decisions.append(record)
        diagnosis = index_diagnosis(case)
        if key in selected:
            _, sample, aliquot, file = selected[key]
            record.update(sample_id=sample["sample_id"], aliquot_id=aliquot["aliquot_id"],
                          file_id=file["file_id"])
        if key not in selected:
            reason = "no_eligible_specimen"
        elif diagnosis is None:
            reason = "ambiguous_or_missing_index"
        elif diagnosis.get("prior_treatment") != "No":
            reason = "prior_treatment_or_unknown"
        elif not valid_time(sample, diagnosis):
            reason = "timing_conflict"
        else:
            record["diagnosis_id"] = diagnosis["diagnosis_id"]
            ascertainment[follow_up_screen(diagnosis, case.get("demographic", {}))] += 1
            labels = dict(candidates(diagnosis))
            record["labels"] = labels
            for name, value in labels.items():
                classes[name][value] += 1
            if diagnosis.get("ajcc_staging_system_edition") != "7th":
                reason = "unsupported_or_missing_edition"
            elif "nodal7" not in labels:
                reason = "unknown_n"
            else:
                reason = "eligible"
                label = labels["nodal7"]
                site = case["tissue_source_site"]["code"]
                sites[site][label] += 1
                flags["procedure_unknown"] += sample.get("days_to_sample_procurement") is None
                flags["receipt_unknown"] += sample.get("days_to_collection") is None
                flags["unknown_preservation"] += sample.get("preservation_method") == "Unknown"
                flags["treatment_dates_unknown"] += not any(
                    t.get("days_to_treatment_start") is not None
                    for t in diagnosis.get("treatments", []))
                for kind, value in (("preservation", sample.get("preservation_method")),
                                    ("batch", file["analysis"]["workflow_version"]),
                                    ("procedure", sample.get("days_to_sample_procurement") is not None)):
                    classes[f"{kind}/{value}"][label] += 1
        record["decision"] = reason
        counts[reason] += 1
    if (len({d["case_id"] for d in decisions}) != len(cases)
            or sum(counts.values()) != len(cases) or sum(classes["nodal7"].values()) != counts["eligible"]
            or sum(sum(site.values()) for site in sites.values()) != counts["eligible"]):
        raise ValueError("Cohort flow does not reconcile")
    return dict(counts=counts, classes=classes, flags=flags, sites=sites, decisions=decisions,
                ascertainment=ascertainment)


def half_width(n):
    return round(1.96 / (2 * sqrt(n + 1.96**2)), 4) if n else None


def precision(counts):
    """Conservative half widths for marginal recall, never a model score."""
    if len(counts) < 2 or any(type(n) is not int or n < 0 for n in counts):
        raise ValueError("Invalid class supports")
    policy = SPEC["split"]
    test = [ceil(n / 5) for n in counts]
    dev = [n - held for n, held in zip(counts, test)]
    k = next((k for k in policy["development_folds"]
              if min(dev) >= policy["min_development_per_class"]
              and min(dev) // k >= policy["min_validation_per_class_per_fold"]), None)
    return dict(eligible=counts, test=test, development=dev,
                validation=[[n // k, ceil(n / k)] for n in dev] if k else None,
                pooled_half_width=list(map(half_width, dev)), test_half_width=list(map(half_width, test)),
                largest_k=k)
