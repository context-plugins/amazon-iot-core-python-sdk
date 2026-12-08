from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateStreamResponse(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    """The stream ID."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="streamArn")
    """The stream ARN."""

    description: Optional[str] = UNSET
    """A description of the stream."""

    stream_version: Optional[int] = Field(default=UNSET, alias="streamVersion")
    """The stream version."""


class UpdateStreamResponseDict(TypedDict):
    stream_id: NotRequired[str]
    stream_arn: NotRequired[str]
    description: NotRequired[str]
    stream_version: NotRequired[int]
