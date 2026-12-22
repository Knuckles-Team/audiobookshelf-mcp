"""The effect of an operation whose HTTP verb says something else.

The served annotations follow the verb. The server changes data on some GET
requests and only reads on some POST requests, so these methods name the verb
that fits their effect. The request itself is not changed.
"""

from collections.abc import Callable
from typing import Any

from scion_sdk.mcp.destructive import destructive_operation

_SERVED_VERB = "__http_method__"


def changes_on_get[F: Callable[..., Any]](method: F) -> F:
    """Declare a GET operation that changes data or sends something."""
    setattr(method, _SERVED_VERB, "POST")
    return destructive_operation(method)


def reads_on_post[F: Callable[..., Any]](method: F) -> F:
    """Declare a POST operation that only reads."""
    setattr(method, _SERVED_VERB, "GET")
    return method
