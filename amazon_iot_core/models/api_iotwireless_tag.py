from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiIotwirelessTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """The tag's key value."""

    value: str = Field(alias="Value")
    """The tag's value."""


class ApiIotwirelessTagDict(TypedDict):
    key: str
    value: str
