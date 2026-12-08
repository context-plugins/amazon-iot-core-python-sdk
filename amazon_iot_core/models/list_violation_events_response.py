from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .violation_event import ViolationEvent, ViolationEventDict


class ListViolationEventsResponse(SdkBaseModel):
    violation_events: Optional[list[ViolationEvent]] = Field(default=UNSET, alias="violationEvents")
    """The security profile violation alerts issued for this account during the given time period, potentially filtered
    by security profile, behavior violated, or thing (device) violating."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListViolationEventsResponseDict(TypedDict):
    violation_events: NotRequired[list[ViolationEventDict]]
    next_token: NotRequired[str]
