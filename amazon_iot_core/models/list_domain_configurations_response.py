from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_configuration_summary import DomainConfigurationSummary, DomainConfigurationSummaryDict


class ListDomainConfigurationsResponse(SdkBaseModel):
    domain_configurations: Optional[list[DomainConfigurationSummary]] = Field(
        default=UNSET, alias="domainConfigurations"
    )
    """A list of objects that contain summary information about the user's domain configurations."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The marker for the next set of results."""


class ListDomainConfigurationsResponseDict(TypedDict):
    domain_configurations: NotRequired[list[DomainConfigurationSummaryDict]]
    next_marker: NotRequired[str]
