from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_positioning import SidewalkPositioning, SidewalkPositioningDict


class SidewalkStartImportInfo(SdkBaseModel):
    device_creation_file: Optional[str] = Field(default=UNSET, alias="DeviceCreationFile")
    """The CSV file contained in an S3 bucket that's used for adding devices to an import task."""

    role: Optional[str] = Field(default=UNSET, alias="Role")
    """The IAM role that allows AWS IoT Wireless to access the CSV file in the S3 bucket."""

    positioning: Optional[SidewalkPositioning] = Field(default=UNSET, alias="Positioning")


class SidewalkStartImportInfoDict(TypedDict):
    device_creation_file: NotRequired[str]
    role: NotRequired[str]
    positioning: NotRequired[SidewalkPositioningDict]
