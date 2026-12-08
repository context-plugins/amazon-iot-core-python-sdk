from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_positioning import SidewalkPositioning, SidewalkPositioningDict


class SidewalkGetStartImportInfo(SdkBaseModel):
    device_creation_file_list: Optional[list[str]] = Field(default=UNSET, alias="DeviceCreationFileList")
    """List of Sidewalk devices that are added to the import task."""

    role: Optional[str] = Field(default=UNSET, alias="Role")
    """The IAM role that allows AWS IoT Wireless to access the CSV file in the S3 bucket."""

    positioning: Optional[SidewalkPositioning] = Field(default=UNSET, alias="Positioning")


class SidewalkGetStartImportInfoDict(TypedDict):
    device_creation_file_list: NotRequired[list[str]]
    role: NotRequired[str]
    positioning: NotRequired[SidewalkPositioningDict]
