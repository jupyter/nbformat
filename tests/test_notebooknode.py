from __future__ import annotations

import copy

from nbformat import v4


def test_deepcopy_preserves_shared_lists():
    tags = ["review"]
    nb = v4.new_notebook(cells=[v4.new_code_cell("x = 1"), v4.new_code_cell("x + 1")])
    for cell in nb.cells:
        cell.metadata.tags = tags

    copied = copy.deepcopy(nb)
    assert copied.cells[0].metadata.tags is not tags
    assert copied.cells[0].metadata.tags is copied.cells[1].metadata.tags
