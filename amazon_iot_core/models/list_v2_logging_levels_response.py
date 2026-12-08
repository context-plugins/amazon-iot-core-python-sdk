from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_target_configuration import LogTargetConfiguration, LogTargetConfigurationDict


class ListV2LoggingLevelsResponse(SdkBaseModel):
    log_target_configurations: Optional[list[LogTargetConfiguration]] = Field(
        default=UNSET, alias="logTargetConfigurations"
    )
    """The logging configuration for a target."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListV2LoggingLevelsResponseDict(TypedDict):
    log_target_configurations: NotRequired[list[LogTargetConfigurationDict]]
    next_token: NotRequired[str]
