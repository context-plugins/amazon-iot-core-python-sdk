from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendDirectMessageResponse(SdkBaseModel):
    message: Optional[str] = UNSET
    """The status message indicating the result of the operation."""

    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """A unique identifier for the request. Include this value when contacting Amazon Web Services Support for
    troubleshooting."""


class SendDirectMessageResponseDict(TypedDict):
    message: NotRequired[str]
    trace_id: NotRequired[str]
