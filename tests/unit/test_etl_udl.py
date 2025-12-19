import pytest

from itsm_sdk.etl import ETLPipeline
from itsm_sdk.udl import UDLManager, UDLNodeType


def test_etl_normalize_record_requires_content():
    etl = ETLPipeline()
    with pytest.raises(ValueError):
        etl.normalize_record(source="x", source_id="1", title="t", content="   ")


def test_udl_upsert_and_search_and_delete():
    udl = UDLManager()
    node = udl.upsert(
        node_type=UDLNodeType.document,
        source="docs",
        source_id="doc-1",
        title="Hello",
        content="Hello world",
        metadata={"k": "v"},
    )
    assert udl.get(node.node_id) is not None
    results = udl.search("world")
    assert any(r.node_id == node.node_id for r in results)
    assert udl.soft_delete(node.node_id) is True
    assert udl.get(node.node_id) is None
    assert udl.get(node.node_id, include_deleted=True) is not None


