from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpUrlDestinationProperties(SdkBaseModel):
    confirmation_url: Optional[str] = Field(default=UNSET, alias="confirmationUrl")
    """The URL used to confirm the HTTP topic rule destination URL."""


class HttpUrlDestinationPropertiesDict(TypedDict):
    confirmation_url: NotRequired[str]
