from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcDestinationConfiguration(SdkBaseModel):
    subnet_ids: list[str] = Field(alias="subnetIds")
    """The subnet IDs of the VPC destination."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="securityGroups")
    """The security groups of the VPC destination."""

    vpc_id: str = Field(alias="vpcId")
    """The ID of the VPC."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of a role that has permission to create and attach to elastic network interfaces (ENIs)."""


class VpcDestinationConfigurationDict(TypedDict):
    subnet_ids: list[str]
    security_groups: NotRequired[list[str]]
    vpc_id: str
    role_arn: str
