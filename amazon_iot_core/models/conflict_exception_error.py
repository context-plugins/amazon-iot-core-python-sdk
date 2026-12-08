from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """A resource with the same name already exists."""


class ConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_id: NotRequired[str]
