from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .percent_pair import PercentPair, PercentPairDict


class GetPercentilesResponse(SdkBaseModel):
    percentiles: Optional[list[PercentPair]] = UNSET
    """The percentile values of the aggregated fields."""


class GetPercentilesResponseDict(TypedDict):
    percentiles: NotRequired[list[PercentPairDict]]
