from typing import Any

from scion_sdk.mcp.destructive import destructive_operation

from .api_client_base import ApiClientBase


class ApiClientAuthors(ApiClientBase):
    """Author operations (Audiobookshelf ``Authors`` tag)."""

    def get_author_by_id(self, id: str, **params: Any) -> dict[str, Any]:
        """Get a single author by id (supports include/library params)."""
        return self.request(
            "GET", self._path("api", "authors", id), params=params or None
        )

    @destructive_operation
    def update_author_by_id(self, id: str, **body: Any) -> dict[str, Any]:
        """Update an author by id."""
        return self.request("PATCH", self._path("api", "authors", id), json=body)

    @destructive_operation
    def delete_author_by_id(self, id: str) -> dict[str, Any]:
        """Delete an author by id."""
        return self.request("DELETE", self._path("api", "authors", id))

    def get_author_image_by_id(self, id: str, **params: Any) -> dict[str, Any]:
        """Get an author's image by id."""
        return self.request(
            "GET", self._path("api", "authors", id, "image"), params=params or None
        )

    @destructive_operation
    def add_author_image_by_id(self, id: str, **body: Any) -> dict[str, Any]:
        """Upload/add an author's image by id."""
        return self.request(
            "POST", self._path("api", "authors", id, "image"), json=body
        )

    @destructive_operation
    def update_author_image_by_id(self, id: str, **body: Any) -> dict[str, Any]:
        """Update an author's image by id."""
        return self.request(
            "PATCH", self._path("api", "authors", id, "image"), json=body
        )

    @destructive_operation
    def delete_author_image_by_id(self, id: str) -> dict[str, Any]:
        """Remove an author's image by id."""
        return self.request("DELETE", self._path("api", "authors", id, "image"))

    @destructive_operation
    def match_author_by_id(
        self, id: str, q: str | None = None, **body: Any
    ) -> dict[str, Any]:
        """Match an author against a metadata provider by id."""
        if q is not None:
            body["q"] = q
        return self.request(
            "POST", self._path("api", "authors", id, "match"), json=body
        )
