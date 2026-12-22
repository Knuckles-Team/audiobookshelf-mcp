from typing import Any

from scion_sdk.mcp.destructive import destructive_operation

from .api_client_base import ApiClientBase
from .effects import changes_on_get


class ApiClientNotification(ApiClientBase):
    """Notification operations (Audiobookshelf ``Notification`` tag)."""

    def get_notification_event_data(self) -> dict[str, Any]:
        """Get the available notification event data."""
        return self.request("GET", "/api/notificationdata")

    def get_notifications(self) -> dict[str, Any]:
        """Get the configured notification settings and notifications."""
        return self.request("GET", "/api/notifications")

    @destructive_operation
    def configure_notification_settings(
        self, body: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Update the global notification settings."""
        body = body or {}
        return self.request("PATCH", "/api/notifications", json=body)

    @destructive_operation
    def create_notification(self, body: dict[str, Any] | None = None) -> dict[str, Any]:
        """Create a new notification."""
        body = body or {}
        return self.request("POST", "/api/notifications", json=body)

    @changes_on_get
    def send_default_test_notification(self) -> dict[str, Any]:
        """Send a default test notification."""
        return self.request("GET", "/api/notifications/test")

    @destructive_operation
    def delete_notification(self, id: str) -> dict[str, Any]:
        """Delete a notification by id."""
        return self.request("DELETE", self._path("api", "notifications", id))

    @destructive_operation
    def update_notification(self, id: str, **body: Any) -> dict[str, Any]:
        """Update a notification by id."""
        return self.request("PATCH", self._path("api", "notifications", id), json=body)

    @changes_on_get
    def send_test_notification(self, id: str) -> dict[str, Any]:
        """Send a test notification for a specific notification by id."""
        return self.request("GET", self._path("api", "notifications", id, "test"))
