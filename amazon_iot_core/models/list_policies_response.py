from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ListPoliciesResponse(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET
    """The descriptions of the policies."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The marker for the next set of results, or null if there are no additional results."""


class ListPoliciesResponseDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
    next_marker: NotRequired[str]
