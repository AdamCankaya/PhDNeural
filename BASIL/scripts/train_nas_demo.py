"""Quarantined Plan-1 entry point. Never open inputs or produce legacy output."""

MESSAGE = "P0: train_nas_demo disabled. Use the isolated synthetic Compose service."


def main(*args, **kwargs):
    raise PermissionError(MESSAGE)


load_cohort = load_ra_cohort = load_ea_cohort = run_nas = main

if __name__ == "__main__":
    raise SystemExit(MESSAGE)
