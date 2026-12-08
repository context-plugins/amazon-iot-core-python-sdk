from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .stream_file import StreamFile, StreamFileDict


class StreamInfo(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    """The stream ID."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="streamArn")
    """The stream ARN."""

    stream_version: Optional[int] = Field(default=UNSET, alias="streamVersion")
    """The stream version."""

    description: Optional[str] = UNSET
    """The description of the stream."""

    files: Optional[list[StreamFile]] = UNSET
    """The files to stream."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date when the stream was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date when the stream was last updated."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """An IAM role IoT assumes to access your S3 files."""


class StreamInfoDict(TypedDict):
    stream_id: NotRequired[str]
    stream_arn: NotRequired[str]
    stream_version: NotRequired[int]
    description: NotRequired[str]
    files: NotRequired[list[StreamFileDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    role_arn: NotRequired[str]
