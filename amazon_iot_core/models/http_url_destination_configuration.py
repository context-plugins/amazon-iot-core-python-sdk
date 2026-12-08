from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpUrlDestinationConfiguration(SdkBaseModel):
    confirmation_url: str = Field(alias="confirmationUrl")
    """The URL IoT uses to confirm ownership of or access to the topic rule destination URL."""


class HttpUrlDestinationConfigurationDict(TypedDict):
    confirmation_url: str
