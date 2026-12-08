from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict


class EventConfigurationsRequest(SdkBaseModel):
    event_configurations: Optional[dict[str, Configuration]] = Field(default=UNSET, alias="eventConfigurations")
    """The new event configuration values."""


class EventConfigurationsRequestDict(TypedDict):
    event_configurations: NotRequired[dict[str, ConfigurationDict]]
