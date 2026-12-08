from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WiFiCellular(SdkBaseModel):
    confidence_percent: Optional[int] = Field(default=UNSET, alias="ConfidencePercent")
    """The confidence level for WiFi and cellular position estimates, expressed as a percentage. This value determines
    the size of the confidence area or uncertainty radius for the estimated position. A higher confidence level produces
    a larger uncertainty radius, while a lower confidence level produces a smaller, more precise radius. Valid range: 50
    to 99 inclusive. If not specified, the default value of 68 is used, which corresponds to approximately one standard
    deviation of the normal distribution."""


class WiFiCellularDict(TypedDict):
    confidence_percent: NotRequired[int]
