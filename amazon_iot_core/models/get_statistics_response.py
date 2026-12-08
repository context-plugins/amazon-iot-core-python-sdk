from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .statistics import Statistics, StatisticsDict


class GetStatisticsResponse(SdkBaseModel):
    statistics: Optional[Statistics] = UNSET


class GetStatisticsResponseDict(TypedDict):
    statistics: NotRequired[StatisticsDict]
