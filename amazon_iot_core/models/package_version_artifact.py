from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class PackageVersionArtifact(SdkBaseModel):
    s3_location: Optional[S3Location] = Field(default=UNSET, alias="s3Location")


class PackageVersionArtifactDict(TypedDict):
    s3_location: NotRequired[S3LocationDict]
