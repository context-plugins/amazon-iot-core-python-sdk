from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPolicyPrincipalsResponse(SdkBaseModel):
    principals: Optional[list[str]] = UNSET
    """The descriptions of the principals."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The marker for the next set of results, or null if there are no additional results."""


class ListPolicyPrincipalsResponseDict(TypedDict):
    principals: NotRequired[list[str]]
    next_marker: NotRequired[str]
