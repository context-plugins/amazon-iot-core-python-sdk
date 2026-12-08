from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .position_configuration_item import PositionConfigurationItem, PositionConfigurationItemDict


class ListPositionConfigurationsResponse(SdkBaseModel):
    position_configuration_list: Optional[list[PositionConfigurationItem]] = Field(
        default=UNSET, alias="PositionConfigurationList"
    )
    """A list of position configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListPositionConfigurationsResponseDict(TypedDict):
    position_configuration_list: NotRequired[list[PositionConfigurationItemDict]]
    next_token: NotRequired[str]
