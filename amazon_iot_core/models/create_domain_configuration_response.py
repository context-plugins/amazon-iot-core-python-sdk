from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDomainConfigurationResponse(SdkBaseModel):
    domain_configuration_name: Optional[str] = Field(default=UNSET, alias="domainConfigurationName")
    """The name of the domain configuration."""

    domain_configuration_arn: Optional[str] = Field(default=UNSET, alias="domainConfigurationArn")
    """The ARN of the domain configuration."""


class CreateDomainConfigurationResponseDict(TypedDict):
    domain_configuration_name: NotRequired[str]
    domain_configuration_arn: NotRequired[str]
