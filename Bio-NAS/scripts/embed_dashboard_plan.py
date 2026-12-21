"""Refresh both offline pages from the canonical master plan."""
from render_master_plan_html import ROOT, main as render_master, render


def main():
    (ROOT / "phd_bio-nas_timeline_dashboard.html").write_text(
        render(), encoding="utf-8", newline="\n")
    return render_master()


if __name__ == "__main__":
    raise SystemExit(main())
