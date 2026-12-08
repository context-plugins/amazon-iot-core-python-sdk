from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiTunnelingIotTag(SdkBaseModel):
    key: str
    """The key of the tag."""

    value: str
    """The value of the tag."""


class ApiTunnelingIotTagDict(TypedDict):
    key: str
    value: str
