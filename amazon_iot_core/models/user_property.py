from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserProperty(SdkBaseModel):
    key: str
    """A key to be specified in UserProperty."""

    value: str
    """A value to be specified in UserProperty."""


class UserPropertyDict(TypedDict):
    key: str
    value: str
