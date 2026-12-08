from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The tag's key."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The tag's value."""


class TagModelDict(TypedDict):
    key: str
    value: NotRequired[str]
