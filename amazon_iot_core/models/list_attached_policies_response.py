from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ListAttachedPoliciesResponse(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET
    """The policies."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The token to retrieve the next set of results, or ``null`` if there are no more results."""


class ListAttachedPoliciesResponseDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
    next_marker: NotRequired[str]
