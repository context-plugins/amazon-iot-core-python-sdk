from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotwirelessConflictExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """Id of the resource in the conflicting operation."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """Type of the resource in the conflicting operation."""


class ApiIotwirelessConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
