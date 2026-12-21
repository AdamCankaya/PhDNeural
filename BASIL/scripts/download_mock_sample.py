"""Quarantined Plan-1 entry point. Never open inputs or produce legacy output."""

MESSAGE = "P0: download_mock_sample disabled. Use the isolated synthetic Compose service."


def main(*args, **kwargs):
    raise PermissionError(MESSAGE)


if __name__ == "__main__":
    raise SystemExit(MESSAGE)
