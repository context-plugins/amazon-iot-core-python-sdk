from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_file import StreamFile, StreamFileDict
from .tag_model import TagModel, TagModelDict


class StreamsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the stream."""

    files: list[StreamFile]
    """The files to stream."""

    role_arn: str = Field(alias="roleArn")
    """An IAM role that allows the IoT service principal to access your S3 files."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage streams."""


class StreamsRequestDict(TypedDict):
    description: NotRequired[str]
    files: list[StreamFileDict]
    role_arn: str
    tags: NotRequired[list[TagModelDict]]
