from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SidewalkUpdateImportInfo(SdkBaseModel):
    device_creation_file: Optional[str] = Field(default=UNSET, alias="DeviceCreationFile")
    """The CSV file contained in an S3 bucket that's used for appending devices to an existing import task."""


class SidewalkUpdateImportInfoDict(TypedDict):
    device_creation_file: NotRequired[str]
