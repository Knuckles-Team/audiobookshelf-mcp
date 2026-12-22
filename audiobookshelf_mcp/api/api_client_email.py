from typing import Any

from scion_sdk.mcp.destructive import destructive_operation

from .api_client_base import ApiClientBase


class ApiClientEmail(ApiClientBase):
    """Email settings and e-reader delivery operations (``Email`` tag)."""

    def get_email_settings(self) -> dict[str, Any]:
        """Get the server email settings."""
        return self.request("GET", "/api/emails/settings")

    @destructive_operation
    def update_email_settings(
        self, body: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Update the server email settings."""
        body = body or {}
        return self.request("PATCH", "/api/emails/settings", json=body)

    @destructive_operation
    def update_ereader_devices(
        self, body: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Update the configured e-reader devices."""
        body = body or {}
        return self.request("POST", "/api/emails/ereader-devices", json=body)

    @destructive_operation
    def send_ebook_to_device(
        self, body: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Send an ebook to a configured e-reader device."""
        body = body or {}
        return self.request("POST", "/api/emails/send-ebook-to-device", json=body)

    @destructive_operation
    def send_test_email(self, body: dict[str, Any] | None = None) -> dict[str, Any]:
        """Send a test email using the configured settings."""
        body = body or {}
        return self.request("POST", "/api/emails/test", json=body)
