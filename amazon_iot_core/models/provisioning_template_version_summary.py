from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProvisioningTemplateVersionSummary(SdkBaseModel):
    version_id: Optional[int] = Field(default=UNSET, alias="versionId")
    """The ID of the fleet provisioning template version."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when the provisioning template version was created"""

    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")
    """True if the provisioning template version is the default version, otherwise false."""


class ProvisioningTemplateVersionSummaryDict(TypedDict):
    version_id: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    is_default_version: NotRequired[bool]
