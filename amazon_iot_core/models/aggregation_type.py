from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr


class AggregationType(SdkBaseModel):
    name: NameOrStr
    """The name of the aggregation type."""

    values: Optional[list[str]] = UNSET
    """A list of the values of aggregation types."""


class AggregationTypeDict(TypedDict):
    name: NameOrStr
    values: NotRequired[list[str]]
