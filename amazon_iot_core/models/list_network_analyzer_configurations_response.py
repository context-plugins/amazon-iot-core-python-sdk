from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_analyzer_configurations import NetworkAnalyzerConfigurations, NetworkAnalyzerConfigurationsDict


class ListNetworkAnalyzerConfigurationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    network_analyzer_configuration_list: Optional[list[NetworkAnalyzerConfigurations]] = Field(
        default=UNSET, alias="NetworkAnalyzerConfigurationList"
    )
    """The list of network analyzer configurations."""


class ListNetworkAnalyzerConfigurationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    network_analyzer_configuration_list: NotRequired[list[NetworkAnalyzerConfigurationsDict]]
