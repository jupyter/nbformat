from __future__ import annotations

from collections import ChainMap, UserDict
from types import MappingProxyType

import nbformat
from nbformat.notebooknode import NotebookNode, from_dict


def test_from_dict_converts_non_dict_mappings():
    proxy = MappingProxyType({"nested": UserDict({"key": "value"})})
    converted = from_dict(proxy)
    assert isinstance(converted, NotebookNode)
    assert isinstance(converted.nested, NotebookNode)
    assert converted.nested.key == "value"

    nested_in_list = from_dict([ChainMap({"a": 1}, {"b": 2})])
    assert isinstance(nested_in_list[0], NotebookNode)
    assert nested_in_list[0].a == 1
    assert nested_in_list[0].b == 2


def test_setitem_and_update_convert_non_dict_mappings():
    nb = nbformat.v4.new_notebook()
    nb.metadata["proxy"] = MappingProxyType({"nested": UserDict({"answer": 42})})
    nb.metadata.update({"chain": ChainMap({"x": 1}, {"y": 2})})

    assert isinstance(nb.metadata["proxy"], NotebookNode)
    assert nb.metadata.proxy.nested.answer == 42
    assert isinstance(nb.metadata["chain"], NotebookNode)
    assert nb.metadata.chain.x == 1
    assert nb.metadata.chain.y == 2

    serialized = nbformat.writes(nb)
    roundtripped = nbformat.reads(serialized, as_version=4)
    assert roundtripped.metadata.proxy.nested.answer == 42
    assert roundtripped.metadata.chain.y == 2
