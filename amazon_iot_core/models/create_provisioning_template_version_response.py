from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateProvisioningTemplateVersionResponse(SdkBaseModel):
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    """The ARN that identifies the provisioning template."""

    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    """The name of the provisioning template."""

    version_id: Optional[int] = Field(default=UNSET, alias="versionId")
    """The version of the provisioning template."""

    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")
    """True if the provisioning template version is the default version, otherwise false."""


class CreateProvisioningTemplateVersionResponseDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    version_id: NotRequired[int]
    is_default_version: NotRequired[bool]
