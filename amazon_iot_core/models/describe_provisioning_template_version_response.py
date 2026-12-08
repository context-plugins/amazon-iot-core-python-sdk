from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeProvisioningTemplateVersionResponse(SdkBaseModel):
    version_id: Optional[int] = Field(default=UNSET, alias="versionId")
    """The provisioning template version ID."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when the provisioning template version was created."""

    template_body: Optional[str] = Field(default=UNSET, alias="templateBody")
    """The JSON formatted contents of the provisioning template version."""

    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")
    """True if the provisioning template version is the default version."""


class DescribeProvisioningTemplateVersionResponseDict(TypedDict):
    version_id: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    template_body: NotRequired[str]
    is_default_version: NotRequired[bool]
