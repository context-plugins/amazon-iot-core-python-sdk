from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gnss_capture import GnssCapture, GnssCaptureDict


class GnssMultiFrame(SdkBaseModel):
    captures: list[GnssCapture] = Field(alias="Captures")
    """List of GNSS scan captures. Each capture contains a payload from a single GNSS scan. The number of captures must
    be 2, 4, 8, 16, or 32."""

    capture_time_accuracy: Optional[float] = Field(default=UNSET, alias="CaptureTimeAccuracy")
    """Optional value that gives the capture time estimate accuracy, in seconds. If capture time accuracy is not
    specified, default value of 300 is used."""

    assist_position: Optional[list[float]] = Field(default=UNSET, alias="AssistPosition")
    """Optional assistance position information, specified using latitude and longitude values in degrees. The
    coordinates are inside the WGS84 reference frame."""

    assist_altitude: Optional[float] = Field(default=UNSET, alias="AssistAltitude")
    """Optional assistance altitude, which is the altitude of the device at capture time, specified in meters above the
    WGS84 reference ellipsoid. This parameter is required when Use2DSolver is enabled."""

    use2_d_solver: Optional[bool] = Field(default=UNSET, alias="Use2DSolver")
    """Optional parameter that forces 2D solve, which modifies the positioning algorithm to a 2D solution problem. When
    this parameter is specified, the assistance altitude should have an accuracy of at least 10 meters."""


class GnssMultiFrameDict(TypedDict):
    captures: list[GnssCaptureDict]
    capture_time_accuracy: NotRequired[float]
    assist_position: NotRequired[list[float]]
    assist_altitude: NotRequired[float]
    use2_d_solver: NotRequired[bool]
