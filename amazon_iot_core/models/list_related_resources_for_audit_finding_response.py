from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_resource import RelatedResource, RelatedResourceDict


class ListRelatedResourcesForAuditFindingResponse(SdkBaseModel):
    related_resources: Optional[list[RelatedResource]] = Field(default=UNSET, alias="relatedResources")
    """The related resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null for the first API call."""


class ListRelatedResourcesForAuditFindingResponseDict(TypedDict):
    related_resources: NotRequired[list[RelatedResourceDict]]
    next_token: NotRequired[str]
