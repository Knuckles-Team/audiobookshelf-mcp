from typing import Any

from scion_sdk.mcp.destructive import destructive_operation

from .api_client_base import ApiClientBase
from .effects import changes_on_get


class ApiClientBackups(ApiClientBase):
    """Audiobookshelf backups operations."""

    def get_backups(
        self,
    ) -> Any:
        """List the server backups."""
        return self.request("GET", self._path("api", "backups"))

    @destructive_operation
    def create_backup(
        self,
    ) -> Any:
        """Create a server backup."""
        return self.request("POST", self._path("api", "backups"))

    @destructive_operation
    def delete_backup(
        self,
        id: str,
    ) -> Any:
        """Delete a server backup."""
        return self.request("DELETE", self._path("api", "backups", id))

    @changes_on_get
    def apply_backup(
        self,
        id: str,
    ) -> Any:
        """Restore a server backup (replaces server data)."""
        return self.request("GET", self._path("api", "backups", id, "apply"))

    @destructive_operation
    def update_backup_path(
        self,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Set the backup directory."""
        return self.request(
            "PATCH", self._path("api", "backups", "path"), json=body or {}
        )
