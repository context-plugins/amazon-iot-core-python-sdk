from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class StreamFile(SdkBaseModel):
    file_id: Optional[int] = Field(default=UNSET, alias="fileId")
    """The file ID."""

    s3_location: Optional[S3Location] = Field(default=UNSET, alias="s3Location")


class StreamFileDict(TypedDict):
    file_id: NotRequired[int]
    s3_location: NotRequired[S3LocationDict]
