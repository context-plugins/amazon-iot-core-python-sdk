from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_violation import ActiveViolation, ActiveViolationDict


class ListActiveViolationsResponse(SdkBaseModel):
    active_violations: Optional[list[ActiveViolation]] = Field(default=UNSET, alias="activeViolations")
    """The list of active violations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListActiveViolationsResponseDict(TypedDict):
    active_violations: NotRequired[list[ActiveViolationDict]]
    next_token: NotRequired[str]
