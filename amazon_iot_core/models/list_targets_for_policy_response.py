from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTargetsForPolicyResponse(SdkBaseModel):
    targets: Optional[list[str]] = UNSET
    """The policy targets."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """A marker used to get the next set of results."""


class ListTargetsForPolicyResponseDict(TypedDict):
    targets: NotRequired[list[str]]
    next_marker: NotRequired[str]
