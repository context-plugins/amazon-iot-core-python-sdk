from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpActionHeader(SdkBaseModel):
    key: str
    """The HTTP header key."""

    value: str
    """The HTTP header value. Substitution templates are supported."""


class HttpActionHeaderDict(TypedDict):
    key: str
    value: str
