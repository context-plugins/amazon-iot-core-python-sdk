from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceAlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message for the exception."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource that caused the exception."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the resource that caused the exception."""


class ResourceAlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_id: NotRequired[str]
    resource_arn: NotRequired[str]
