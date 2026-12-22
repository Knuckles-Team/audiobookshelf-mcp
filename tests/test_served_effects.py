"""Every operation that changes something is served as destructive."""

import pytest
from fastmcp import Client
from scion_sdk.connector import build_server
from scion_sdk.mcp.destructive import is_declared_destructive

from audiobookshelf_mcp.api import ApiClientSystem

CHANGES_ON_GET = (
    "apply_backup",
    "check_new_episodes",
    "clear_episode_download_queue",
    "match_all_library_items",
    "remove_item_from_continue_listening",
    "remove_series_from_continue_listening",
    "send_default_test_notification",
    "send_test_notification",
)
READS_ON_POST = (
    "batch_get_items",
    "check_path_exists",
    "get_feeds_from_opml_text",
    "get_podcast_feed",
)


async def _served():
    result = build_server(
        "audiobookshelf_mcp",
        command_args=["--transport", "stdio", "--auth-type", "none"],
    )
    async with Client(result[1]) as client:
        return {tool.name: tool.annotations for tool in await client.list_tools()}


# spec: CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007
@pytest.mark.spec("CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007")
@pytest.mark.asyncio
async def test_every_change_is_served_as_destructive():
    """The served hints follow the effect, whatever the HTTP verb is."""
    served = await _served()
    for name in CHANGES_ON_GET:
        assert served[f"audiobookshelf_{name}"].destructive_hint is True, name
        assert served[f"audiobookshelf_{name}"].read_only_hint is False, name
    for name in READS_ON_POST:
        assert served[f"audiobookshelf_{name}"].read_only_hint is True, name
    for name, hints in served.items():
        method = getattr(ApiClientSystem, name.removeprefix("audiobookshelf_"), None)
        if method is None:
            continue
        declared = is_declared_destructive(method)
        assert hints.destructive_hint is declared, name
        assert hints.read_only_hint is not declared, name
