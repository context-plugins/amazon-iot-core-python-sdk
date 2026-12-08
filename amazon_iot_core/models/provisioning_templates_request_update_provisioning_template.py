from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provisioning_hook import ProvisioningHook, ProvisioningHookDict


class ProvisioningTemplatesRequestUpdateProvisioningTemplate(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the provisioning template."""

    enabled: Optional[bool] = UNSET
    """True to enable the provisioning template, otherwise false."""

    default_version_id: Optional[int] = Field(default=UNSET, alias="defaultVersionId")
    """The ID of the default provisioning template version."""

    provisioning_role_arn: Optional[str] = Field(default=UNSET, alias="provisioningRoleArn")
    """The ARN of the role associated with the provisioning template. This IoT role grants permission to provision a
    device."""

    pre_provisioning_hook: Optional[ProvisioningHook] = Field(default=UNSET, alias="preProvisioningHook")
    remove_pre_provisioning_hook: Optional[bool] = Field(default=UNSET, alias="removePreProvisioningHook")
    """Removes pre-provisioning hook template."""


class ProvisioningTemplatesRequestUpdateProvisioningTemplateDict(TypedDict):
    description: NotRequired[str]
    enabled: NotRequired[bool]
    default_version_id: NotRequired[int]
    provisioning_role_arn: NotRequired[str]
    pre_provisioning_hook: NotRequired[ProvisioningHookDict]
    remove_pre_provisioning_hook: NotRequired[bool]
