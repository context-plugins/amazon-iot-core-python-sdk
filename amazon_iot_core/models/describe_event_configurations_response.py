from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .configuration import Configuration, ConfigurationDict


class DescribeEventConfigurationsResponse(SdkBaseModel):
    event_configurations: Optional[dict[str, Configuration]] = Field(default=UNSET, alias="eventConfigurations")
    """The event configurations."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The creation date of the event configuration."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date the event configurations were last modified."""


class DescribeEventConfigurationsResponseDict(TypedDict):
    event_configurations: NotRequired[dict[str, ConfigurationDict]]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
