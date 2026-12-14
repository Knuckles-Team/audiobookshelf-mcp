"""CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R005: the library items read carries the media-library-link key edge."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.ingest import ContractSource
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.ingest.source_sync import SourceCheckpointState, SourceSyncRunner
from scion_sdk.links import declaration_problem, get_contract, key_node_id, normalize_key

from audiobookshelf_mcp.api import ApiClientLibraries

pytestmark = pytest.mark.spec("CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R005")

CONTRACT_NAME = "media-library-link"


class _Session:
    """Serves the declared tools from the real client methods over recorded replies."""

    def __init__(self, items: list[dict[str, Any]]) -> None:
        self._client = ApiClientLibraries.__new__(ApiClientLibraries)
        replies = {
            "/api/libraries": {"libraries": [{"id": "lib-1", "name": "Books"}]},
            "/api/libraries/lib-1/items": {"results": items, "total": len(items)},
        }
        self._client.request = MagicMock(
            side_effect=lambda method, path, **_: replies[path]
        )

    async def call_tool(self, name: str, arguments: Any) -> Any:
        if name == "audiobookshelf_get_libraries":
            return self._client.get_libraries()
        assert name == "audiobookshelf_get_library_items"
        return self._client.get_library_items(arguments["id"])

    async def tool_is_read_only(self, name: str) -> bool:
        return True


class _Ingest:
    def __init__(self) -> None:
        self.changes: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.changes.append(changes)
        return SimpleNamespace(batch_digest="d" * 64)


class _Checkpoints:
    async def load(self, connector: str, source_id: str) -> Any:
        return SourceCheckpointState(connector=connector, source_id=source_id), 0

    async def store(self, state: Any, version: int) -> int:
        return version + 1


def _item(
    item_id: str, title: str, year: Any, kind: str = "book"
) -> dict[str, Any]:
    metadata: dict[str, Any] = {"title": title}
    if year is not None:
        metadata["publishedYear"] = year
    return {"id": item_id, "mediaType": kind, "media": {"metadata": metadata}}


def _spec() -> Any:
    declaration = load_declaration("audiobookshelf_mcp")
    return {s.source_id: s for s in declaration.sources}


def _sync(items: list[dict[str, Any]]) -> tuple[Any, list[Any]]:
    sources = _spec()
    ingest = _Ingest()
    runner = SourceSyncRunner(
        connector="audiobookshelf-mcp",
        server="audiobookshelf-mcp",
        session=_Session(items),
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=ContractSource(digest="0" * 64),
    )

    async def run() -> Any:
        await runner.sync(sources["audiobookshelf-libraries"], mode="full")
        return await runner.sync(
            sources["audiobookshelf-library-items"], mode="full", sources=sources
        )

    return asyncio.run(run()), ingest.changes


def test_the_declared_edge_names_the_contract_and_the_peer_role() -> None:
    spec = _spec()["audiobookshelf-library-items"]
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )
    assert declaration_problem(CONTRACT_NAME, "peer", spec.record_type) is None


def test_a_book_carries_the_key_the_contract_mints() -> None:
    report, changes = _sync([_item("li-1", "The Hobbit", "1937")])
    contract = get_contract(CONTRACT_NAME)
    key = normalize_key(contract, "book|The Hobbit|1937")
    node = key_node_id(contract, key)
    batch = changes[-1]
    assert [(r.source.id, r.target, r.relationship) for r in batch.relationships] == [
        ("li-1", node, "hasLinkKey")
    ]
    key_nodes = {e.id: e for e in batch.entities if e.node_type == "LinkKey"}
    assert key_nodes[node].properties == {"contract": CONTRACT_NAME, "key": key}
    assert report.link_refusals == 0


def test_title_case_and_punctuation_reach_the_same_key_node() -> None:
    _, changes = _sync(
        [_item("li-1", "The Hobbit", "1937"), _item("li-2", "  THE HOBBIT! ", "1937")]
    )
    batch = changes[-1]
    assert len({r.target for r in batch.relationships}) == 1
    assert len(batch.relationships) == 2


def test_an_unusable_key_is_refused_for_that_edge_only() -> None:
    report, changes = _sync(
        [
            _item("li-1", "The Hobbit", "1937"),
            _item("li-2", "Dune", "n/a"),
            _item("li-3", "Emma", None),
        ]
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    assert [s.record_id for s in report.link_refusal_samples] == ["li-2"]
    assert report.link_refusal_samples[0].code == "LINK_KEY_INVALID"
    batch = changes[-1]
    assert {r.source.id for r in batch.relationships} == {"li-1"}
    assert {e.id for e in batch.entities if e.node_type == "Book"} == {
        "li-1",
        "li-2",
        "li-3",
    }


def test_the_served_resource_carries_the_contract_edge() -> None:
    import json

    from fastmcp import Client
    from scion_sdk.connector import build_server

    _, mcp = build_server("audiobookshelf_mcp", command_args=[])

    async def read() -> Any:
        async with Client(mcp) as client:
            return json.loads((await client.read_resource("connector://resources"))[0].text)

    served = asyncio.run(read())
    source = next(
        s for s in served["sources"] if s["source_id"] == "audiobookshelf-library-items"
    )
    (edge,) = source["edges"]
    assert (edge["contract"], edge["role"], edge["relationship"]) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )
