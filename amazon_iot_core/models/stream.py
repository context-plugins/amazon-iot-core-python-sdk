from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Stream(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    """The stream ID."""

    file_id: Optional[int] = Field(default=UNSET, alias="fileId")
    """The ID of a file associated with a stream."""


class StreamDict(TypedDict):
    stream_id: NotRequired[str]
    file_id: NotRequired[int]
