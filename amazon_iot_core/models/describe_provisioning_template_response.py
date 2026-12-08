from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_aws_io_t_provisioning_templates_api import TypeAwsIoTProvisioningTemplatesApiOrStr
from .provisioning_hook import ProvisioningHook, ProvisioningHookDict


class DescribeProvisioningTemplateResponse(SdkBaseModel):
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    """The ARN of the provisioning template."""

    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    """The name of the provisioning template."""

    description: Optional[str] = UNSET
    """The description of the provisioning template."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when the provisioning template was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date when the provisioning template was last modified."""

    default_version_id: Optional[int] = Field(default=UNSET, alias="defaultVersionId")
    """The default fleet template version ID."""

    template_body: Optional[str] = Field(default=UNSET, alias="templateBody")
    """The JSON formatted contents of the provisioning template."""

    enabled: Optional[bool] = UNSET
    """True if the provisioning template is enabled, otherwise false."""

    provisioning_role_arn: Optional[str] = Field(default=UNSET, alias="provisioningRoleArn")
    """The ARN of the role associated with the provisioning template. This IoT role grants permission to provision a
    device."""

    pre_provisioning_hook: Optional[ProvisioningHook] = Field(default=UNSET, alias="preProvisioningHook")
    type_: Optional[TypeAwsIoTProvisioningTemplatesApiOrStr] = Field(default=UNSET, alias="type")
    """The type you define in a provisioning template. You can create a template with only one type. You can't change
    the template type after its creation. The default value is FLEET_PROVISIONING. For more information about
    provisioning template, see: Provisioning template."""


class DescribeProvisioningTemplateResponseDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    description: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    default_version_id: NotRequired[int]
    template_body: NotRequired[str]
    enabled: NotRequired[bool]
    provisioning_role_arn: NotRequired[str]
    pre_provisioning_hook: NotRequired[ProvisioningHookDict]
    type_: NotRequired[TypeAwsIoTProvisioningTemplatesApiOrStr]
