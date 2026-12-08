from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GnssCapture(SdkBaseModel):
    payload: str = Field(alias="Payload")
    """Payload that contains the GNSS scan result, or NAV message, in hexadecimal notation."""

    capture_time: Optional[float] = Field(default=UNSET, alias="CaptureTime")
    """Optional parameter that gives an estimate of the time when the GNSS scan information is taken, in seconds GPS
    time (GPST). If capture time is not specified, the local server time is used."""


class GnssCaptureDict(TypedDict):
    payload: str
    capture_time: NotRequired[float]
