"""Keep the shared QC dashboard's table headings readable in TraitMech."""

from pathlib import Path

DASHBOARD = Path(__file__).resolve().parents[1] / "dashboard/index.html"
RULE = "  .table-scroll { overflow-wrap: normal; }\n"


def render_shell(html: str) -> str:
    """Let the existing table region scroll before splitting a word."""
    if html.count("</style>") != 1 or 'class="table-scroll"' not in html:
        raise ValueError("Shared dashboard changed. Check its stylesheet and table region.")
    if RULE in html:
        return html
    return html.replace("</style>", RULE + "</style>")


if __name__ == "__main__":
    DASHBOARD.write_text(render_shell(DASHBOARD.read_text()))
