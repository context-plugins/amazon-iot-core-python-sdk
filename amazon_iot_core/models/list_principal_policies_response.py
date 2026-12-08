from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ListPrincipalPoliciesResponse(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET
    """The policies."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The marker for the next set of results, or null if there are no additional results."""


class ListPrincipalPoliciesResponseDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
    next_marker: NotRequired[str]
