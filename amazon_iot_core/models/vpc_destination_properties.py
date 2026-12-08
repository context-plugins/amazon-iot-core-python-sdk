from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcDestinationProperties(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The subnet IDs of the VPC destination."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="securityGroups")
    """The security groups of the VPC destination."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The ID of the VPC."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of a role that has permission to create and attach to elastic network interfaces (ENIs)."""


class VpcDestinationPropertiesDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_groups: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    role_arn: NotRequired[str]
