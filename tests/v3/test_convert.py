from __future__ import annotations

from nbformat.v3 import new_heading_cell
from nbformat.v3.convert import heading_to_md


def test_heading_to_md_level_is_capped():
    # Same unbounded `level` as the v4 upgrade path, reached by convert(nb, 2).
    for level in (6, 7, 10**7):
        cell = new_heading_cell(source="foo", level=level)
        heading_to_md(cell)
        assert cell.cell_type == "markdown"
        assert cell.source == "###### foo"
