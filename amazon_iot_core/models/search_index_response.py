from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_document import ThingDocument, ThingDocumentDict
from .thing_group_document import ThingGroupDocument, ThingGroupDocumentDict


class SearchIndexResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token used to get the next set of results, or null if there are no additional results."""

    things: Optional[list[ThingDocument]] = UNSET
    """The things that match the search query."""

    thing_groups: Optional[list[ThingGroupDocument]] = Field(default=UNSET, alias="thingGroups")
    """The thing groups that match the search query."""


class SearchIndexResponseDict(TypedDict):
    next_token: NotRequired[str]
    things: NotRequired[list[ThingDocumentDict]]
    thing_groups: NotRequired[list[ThingGroupDocumentDict]]
