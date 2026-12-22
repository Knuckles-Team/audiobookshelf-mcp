from typing import Any

from scion_sdk.mcp.destructive import destructive_operation

from .api_client_base import ApiClientBase
from .effects import changes_on_get, reads_on_post


class ApiClientPodcasts(ApiClientBase):
    """Podcast operations (Audiobookshelf ``Podcasts`` tag)."""

    @destructive_operation
    def create_podcast(self, body: dict[str, Any] | None = None) -> dict[str, Any]:
        """Create a new podcast library item."""
        body = body or {}
        return self.request("POST", "/api/podcasts", json=body)

    @reads_on_post
    def get_podcast_feed(self, body: dict[str, Any] | None = None) -> dict[str, Any]:
        """Fetch a podcast RSS feed by URL."""
        body = body or {}
        return self.request("POST", "/api/podcasts/feed", json=body)

    @destructive_operation
    def bulk_create_podcasts_from_opml_feed(
        self, body: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Bulk create podcasts from an OPML feed."""
        body = body or {}
        return self.request("POST", "/api/podcasts/opml/create", json=body)

    @reads_on_post
    def get_feeds_from_opml_text(
        self, body: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Parse feeds from raw OPML text."""
        body = body or {}
        return self.request("POST", "/api/podcasts/opml/parse", json=body)

    @changes_on_get
    def check_new_episodes(self, id: str) -> dict[str, Any]:
        """Check for new episodes for a podcast by id."""
        return self.request("GET", self._path("api", "podcasts", id, "checknew"))

    @changes_on_get
    def clear_episode_download_queue(self, id: str) -> dict[str, Any]:
        """Clear the episode download queue for a podcast by id."""
        return self.request("GET", self._path("api", "podcasts", id, "clear-queue"))

    @destructive_operation
    def download_episodes(self, id: str, **body: Any) -> dict[str, Any]:
        """Queue episodes for download for a podcast by id."""
        return self.request(
            "POST", self._path("api", "podcasts", id, "download-episodes"), json=body
        )

    def get_episode_downloads(self, id: str) -> dict[str, Any]:
        """Get the current episode download queue for a podcast by id."""
        return self.request("GET", self._path("api", "podcasts", id, "downloads"))

    def get_episode(self, id: str, episode_id: str) -> dict[str, Any]:
        """Get a single podcast episode by id."""
        return self.request(
            "GET", self._path("api", "podcasts", id, "episode", episode_id)
        )

    @destructive_operation
    def update_episode(self, id: str, episode_id: str, **body: Any) -> dict[str, Any]:
        """Update a podcast episode by id."""
        return self.request(
            "PATCH", self._path("api", "podcasts", id, "episode", episode_id), json=body
        )

    @destructive_operation
    def remove_episode(self, id: str, episode_id: str) -> dict[str, Any]:
        """Remove a podcast episode by id."""
        return self.request(
            "DELETE", self._path("api", "podcasts", id, "episode", episode_id)
        )

    @destructive_operation
    def quick_match_episodes(self, id: str, **body: Any) -> dict[str, Any]:
        """Quick-match a podcast's episodes against a feed by id."""
        return self.request(
            "POST", self._path("api", "podcasts", id, "match-episodes"), json=body
        )

    def find_episode(self, id: str, **params: Any) -> dict[str, Any]:
        """Search for a podcast episode by id."""
        return self.request(
            "GET",
            self._path("api", "podcasts", id, "search-episode"),
            params=params or None,
        )
