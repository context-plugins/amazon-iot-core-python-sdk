from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateProvisioningTemplateResponse(SdkBaseModel):
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    """The ARN that identifies the provisioning template."""

    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    """The name of the provisioning template."""

    default_version_id: Optional[int] = Field(default=UNSET, alias="defaultVersionId")
    """The default version of the provisioning template."""


class CreateProvisioningTemplateResponseDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    default_version_id: NotRequired[int]
