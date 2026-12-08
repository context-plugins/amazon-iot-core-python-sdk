from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_destination import S3Destination, S3DestinationDict


class Destination(SdkBaseModel):
    s3_destination: Optional[S3Destination] = Field(default=UNSET, alias="s3Destination")


class DestinationDict(TypedDict):
    s3_destination: NotRequired[S3DestinationDict]
