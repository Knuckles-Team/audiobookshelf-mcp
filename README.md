# Audiobookshelf

[Pages](https://knuckles-team.github.io/audiobookshelf-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=audiobookshelf-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/audiobookshelf-mcp)](https://pypi.org/project/audiobookshelf-mcp/) [![License](https://img.shields.io/pypi/l/audiobookshelf-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/audiobookshelf-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/audiobookshelf-mcp/actions/workflows/connector.yml)

Browse and manage your Audiobookshelf audiobook and podcast libraries, listening progress, users and server settings.

## What you can ask

- What audiobooks am I in the middle of, and how far along is each one?
- Search my library for books by Terry Pratchett and add them to a new collection.
- Check my podcast library for new episodes and download them.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Audiobookshelf tools")`. Arbora serves this connector as the fleet server `audiobookshelf-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `audiobookshelf-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install audiobookshelf-mcp
AUDIOBOOKSHELF_URL=https://audiobookshelf.example.com AUDIOBOOKSHELF_TOKEN=your-api-token audiobookshelf-mcp --transport stdio
```

## Example

Returns your libraries with their names and media types; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "audiobookshelf-mcp",
        "tool": "audiobookshelf_get_libraries",
        "arguments": {},
    },
)
```

## Tools by purpose

167 tools; 69 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Libraries | List, create, update, order, scan and delete libraries, and read their contents, statistics and filter data. | `audiobookshelf_check_path_exists`, `audiobookshelf_create_library`, `audiobookshelf_delete_library_by_id`, `audiobookshelf_delete_library_issues`, `audiobookshelf_order_libraries`, `audiobookshelf_remove_library_items_with_issues`, `audiobookshelf_scan_library`, `audiobookshelf_update_library_by_id` |
| Books and items | Read, edit, scan, match, embed metadata into, encode and delete library items, singly or in batches, and manage their covers and chapters. | `audiobookshelf_batch_delete_items`, `audiobookshelf_batch_embed_metadata`, `audiobookshelf_batch_get_items`, `audiobookshelf_batch_quickmatch_items`, `audiobookshelf_batch_scan_items`, `audiobookshelf_batch_update_items`, `audiobookshelf_cancel_item_m4b_encode`, `audiobookshelf_delete_item`, `audiobookshelf_delete_item_cover`, `audiobookshelf_delete_item_file`, `audiobookshelf_embed_item_metadata`, `audiobookshelf_encode_item_m4b`, `audiobookshelf_match_item`, `audiobookshelf_purge_cache`, `audiobookshelf_purge_items_cache`, `audiobookshelf_scan_item`, `audiobookshelf_update_item_chapters`, `audiobookshelf_update_item_cover`, `audiobookshelf_update_item_media`, `audiobookshelf_upload_item_cover` |
| Search | Search a library, books, authors, chapters, podcasts and cover images. | none |
| Podcasts and episodes | Add podcasts, import feeds from OPML, check for and download new episodes, and manage episodes. | `audiobookshelf_bulk_create_podcasts_from_opml_feed`, `audiobookshelf_create_podcast`, `audiobookshelf_download_episodes`, `audiobookshelf_get_feeds_from_opml_text`, `audiobookshelf_get_podcast_feed`, `audiobookshelf_quick_match_episodes`, `audiobookshelf_remove_episode`, `audiobookshelf_update_episode` |
| Collections and playlists | Create, change and delete collections and playlists and add or remove books and items. | `audiobookshelf_add_book_to_collection`, `audiobookshelf_add_item_to_playlist`, `audiobookshelf_batch_add_books_to_collection`, `audiobookshelf_batch_add_items_to_playlist`, `audiobookshelf_batch_remove_books_from_collection`, `audiobookshelf_batch_remove_items_from_playlist`, `audiobookshelf_create_collection`, `audiobookshelf_create_playlist`, `audiobookshelf_create_playlist_from_collection`, `audiobookshelf_delete_collection`, `audiobookshelf_delete_playlist`, `audiobookshelf_remove_book_from_collection`, `audiobookshelf_remove_item_from_playlist`, `audiobookshelf_update_collection`, `audiobookshelf_update_playlist` |
| Authors and series | Read, update, match and delete authors and their images, and read or update series. | `audiobookshelf_add_author_image_by_id`, `audiobookshelf_delete_author_by_id`, `audiobookshelf_delete_author_image_by_id`, `audiobookshelf_match_author_by_id`, `audiobookshelf_update_author_by_id`, `audiobookshelf_update_author_image_by_id`, `audiobookshelf_update_series` |
| Tags and genres | List, rename and delete tags and genres. | `audiobookshelf_delete_genre`, `audiobookshelf_delete_tag`, `audiobookshelf_rename_genre`, `audiobookshelf_rename_tag` |
| My listening | See what you are listening to, set progress and bookmarks, and read your own listening statistics. | `audiobookshelf_batch_update_my_progress`, `audiobookshelf_create_my_bookmark`, `audiobookshelf_delete_my_bookmark`, `audiobookshelf_delete_my_progress`, `audiobookshelf_sync_local_progress`, `audiobookshelf_update_my_bookmark`, `audiobookshelf_update_my_episode_progress`, `audiobookshelf_update_my_progress` |
| Playback sessions | Start playback, sync and close listening sessions, and read or delete sessions and server-wide listening statistics. | `audiobookshelf_batch_delete_sessions`, `audiobookshelf_close_session`, `audiobookshelf_delete_session`, `audiobookshelf_play_item`, `audiobookshelf_play_item_episode`, `audiobookshelf_sync_session` |
| Users and access | Manage users, API keys and sign-in settings, and see who is online. | `audiobookshelf_authorize`, `audiobookshelf_change_my_password`, `audiobookshelf_create_api_key`, `audiobookshelf_create_user`, `audiobookshelf_delete_api_key`, `audiobookshelf_delete_user`, `audiobookshelf_update_api_key`, `audiobookshelf_update_auth_settings`, `audiobookshelf_update_user` |
| Notifications | Configure, create, test and delete server notifications. | `audiobookshelf_configure_notification_settings`, `audiobookshelf_create_notification`, `audiobookshelf_delete_notification`, `audiobookshelf_update_notification` |
| Backups | Create, list, restore and delete server backups and set the backup path. | `audiobookshelf_create_backup`, `audiobookshelf_delete_backup`, `audiobookshelf_update_backup_path` |
| Server and e-readers | Check server health and logs, change server, email and sorting settings, and send e-books to e-reader devices. | `audiobookshelf_send_ebook_to_device`, `audiobookshelf_send_test_email`, `audiobookshelf_update_email_settings`, `audiobookshelf_update_ereader_devices`, `audiobookshelf_update_server_settings`, `audiobookshelf_update_sorting_prefixes` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `AUDIOBOOKSHELF_URL` | yes | Address of your Audiobookshelf server. |
| `AUDIOBOOKSHELF_TOKEN` | yes | An API token from your Audiobookshelf user settings. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
