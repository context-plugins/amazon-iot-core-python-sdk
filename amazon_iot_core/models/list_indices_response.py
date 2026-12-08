from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIndicesResponse(SdkBaseModel):
    index_names: Optional[list[str]] = Field(default=UNSET, alias="indexNames")
    """The index names."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token used to get the next set of results, or null if there are no additional results."""


class ListIndicesResponseDict(TypedDict):
    index_names: NotRequired[list[str]]
    next_token: NotRequired[str]
