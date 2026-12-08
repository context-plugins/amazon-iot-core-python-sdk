from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_type import ServiceTypeOrStr


class DomainConfigurationSummary(SdkBaseModel):
    domain_configuration_name: Optional[str] = Field(default=UNSET, alias="domainConfigurationName")
    """The name of the domain configuration. This value must be unique to a region."""

    domain_configuration_arn: Optional[str] = Field(default=UNSET, alias="domainConfigurationArn")
    """The ARN of the domain configuration."""

    service_type: Optional[ServiceTypeOrStr] = Field(default=UNSET, alias="serviceType")
    """The type of service delivered by the endpoint."""


class DomainConfigurationSummaryDict(TypedDict):
    domain_configuration_name: NotRequired[str]
    domain_configuration_arn: NotRequired[str]
    service_type: NotRequired[ServiceTypeOrStr]
