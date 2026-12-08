from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartSingleWirelessDeviceImportTaskResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The import task ID."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN (Amazon Resource Name) of the import task."""


class StartSingleWirelessDeviceImportTaskResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
