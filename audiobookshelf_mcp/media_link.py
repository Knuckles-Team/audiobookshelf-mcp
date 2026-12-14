"""The shared media-item link key the library items read carries (SCION-SOURCE-INGEST-R926.15).

The ``media-library-link`` contract keys a media item by the SHA-256 of
``kind|title|year``. This module only assembles that raw string from a library
item; the contract's own normalizer folds the title and mints the key, so no key
rule is repeated here.
"""

from __future__ import annotations

from typing import Any

#: The item field the declared library items source reads the key from.
LINK_KEY_FIELD = "mediaLinkKey"

#: The library item kinds that take a key.
_KINDS = frozenset({"book", "podcast"})


def media_link_key(item: dict[str, Any]) -> str | None:
    """``kind|title|year`` for an item that names a kind, a title and a published year, else ``None``."""
    kind = str(item.get("mediaType") or "").strip().lower()
    media = item.get("media")
    metadata = media.get("metadata") if isinstance(media, dict) else None
    metadata = metadata if isinstance(metadata, dict) else {}
    title = str(metadata.get("title") or "").strip()
    year = str(metadata.get("publishedYear") or "").strip()
    if kind not in _KINDS or not title or not year:
        return None
    return f"{kind}|{title}|{year}"


def with_media_link_keys(result: Any) -> Any:
    """``result`` with the link key set on every library item of its ``results`` list that has one."""
    items = result.get("results") if isinstance(result, dict) else None
    for item in items if isinstance(items, list) else ():
        if isinstance(item, dict):
            key = media_link_key(item)
            if key is not None:
                item[LINK_KEY_FIELD] = key
    return result
