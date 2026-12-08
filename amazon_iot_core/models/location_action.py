from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location_timestamp import LocationTimestamp, LocationTimestampDict


class LocationAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The IAM role that grants permission to write to the Amazon Location resource."""

    tracker_name: str = Field(alias="trackerName")
    """The name of the tracker resource in Amazon Location in which the location is updated."""

    device_id: str = Field(alias="deviceId")
    """The unique ID of the device providing the location data."""

    timestamp: Optional[LocationTimestamp] = UNSET
    latitude: str
    """A string that evaluates to a double value that represents the latitude of the device's location."""

    longitude: str
    """A string that evaluates to a double value that represents the longitude of the device's location."""


class LocationActionDict(TypedDict):
    role_arn: str
    tracker_name: str
    device_id: str
    timestamp: NotRequired[LocationTimestampDict]
    latitude: str
    longitude: str
