"""Quarantined Plan-1 entry point. Never open inputs or produce legacy output."""

MESSAGE = "P0: build_dashboard disabled. Use the isolated synthetic Compose service."


def main(*args, **kwargs):
    raise PermissionError(MESSAGE)


build_html = disease_row = load_matching_summary = main

if __name__ == "__main__":
    raise SystemExit(MESSAGE)
