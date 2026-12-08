from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_file import StreamFile, StreamFileDict


class StreamsRequestUpdateStream(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the stream."""

    files: Optional[list[StreamFile]] = UNSET
    """The files associated with the stream."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """An IAM role that allows the IoT service principal assumes to access your S3 files."""


class StreamsRequestUpdateStreamDict(TypedDict):
    description: NotRequired[str]
    files: NotRequired[list[StreamFileDict]]
    role_arn: NotRequired[str]
