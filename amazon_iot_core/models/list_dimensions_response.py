from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDimensionsResponse(SdkBaseModel):
    dimension_names: Optional[list[str]] = Field(default=UNSET, alias="dimensionNames")
    """A list of the names of the defined dimensions. Use DescribeDimension to get details for a dimension."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListDimensionsResponseDict(TypedDict):
    dimension_names: NotRequired[list[str]]
    next_token: NotRequired[str]
