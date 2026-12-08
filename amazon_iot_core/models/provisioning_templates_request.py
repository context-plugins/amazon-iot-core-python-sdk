from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_io_t_provisioning_templates_api import TypeAwsIoTProvisioningTemplatesApiOrStr
from .provisioning_hook import ProvisioningHook, ProvisioningHookDict
from .tag_model import TagModel, TagModelDict


class ProvisioningTemplatesRequest(SdkBaseModel):
    template_name: str = Field(alias="templateName")
    """The name of the provisioning template."""

    description: Optional[str] = UNSET
    """The description of the provisioning template."""

    template_body: str = Field(alias="templateBody")
    """The JSON formatted contents of the provisioning template."""

    enabled: Optional[bool] = UNSET
    """True to enable the provisioning template, otherwise false."""

    provisioning_role_arn: str = Field(alias="provisioningRoleArn")
    """The role ARN for the role associated with the provisioning template. This IoT role grants permission to provision
    a device."""

    pre_provisioning_hook: Optional[ProvisioningHook] = Field(default=UNSET, alias="preProvisioningHook")
    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the provisioning template. For URI Request parameters use format:
    ...key1=value1&key2=value2... For the CLI command-line parameter use format: &&tags "key1=value1&key2=value2..." For
    the cli-input-json file use format: "tags": "key1=value1&key2=value2..."
    """

    type_: Optional[TypeAwsIoTProvisioningTemplatesApiOrStr] = Field(default=UNSET, alias="type")
    """The type you define in a provisioning template. You can create a template with only one type. You can't change
    the template type after its creation. The default value is FLEET_PROVISIONING. For more information about
    provisioning template, see: Provisioning template."""


class ProvisioningTemplatesRequestDict(TypedDict):
    template_name: str
    description: NotRequired[str]
    template_body: str
    enabled: NotRequired[bool]
    provisioning_role_arn: str
    pre_provisioning_hook: NotRequired[ProvisioningHookDict]
    tags: NotRequired[list[TagModelDict]]
    type_: NotRequired[TypeAwsIoTProvisioningTemplatesApiOrStr]
