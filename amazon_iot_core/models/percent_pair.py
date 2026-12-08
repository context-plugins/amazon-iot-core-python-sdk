from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PercentPair(SdkBaseModel):
    percent: Optional[float] = UNSET
    """The percentile."""

    value: Optional[float] = UNSET
    """The value of the percentile."""


class PercentPairDict(TypedDict):
    percent: NotRequired[float]
    value: NotRequired[float]
