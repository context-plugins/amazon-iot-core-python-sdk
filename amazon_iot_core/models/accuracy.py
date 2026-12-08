from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Accuracy(SdkBaseModel):
    horizontal_accuracy: Optional[float] = Field(default=UNSET, alias="HorizontalAccuracy")
    """The horizontal accuracy of the estimated position, which is the difference between the estimated location and the
    actual device location."""

    vertical_accuracy: Optional[float] = Field(default=UNSET, alias="VerticalAccuracy")
    """The vertical accuracy of the estimated position, which is the difference between the estimated altitude and
    actual device latitude in meters."""


class AccuracyDict(TypedDict):
    horizontal_accuracy: NotRequired[float]
    vertical_accuracy: NotRequired[float]
