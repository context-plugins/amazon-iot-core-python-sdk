from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CommandPayload(SdkBaseModel):
    content: Optional[str] = UNSET
    """The static payload file for the command."""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The content type that specifies the format type of the payload file. This field must use a type/subtype format,
    such as application/json. For information about various content types, see Common MIME types."""


class CommandPayloadDict(TypedDict):
    content: NotRequired[str]
    content_type: NotRequired[str]
