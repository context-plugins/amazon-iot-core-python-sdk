from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PolicyVersion(SdkBaseModel):
    version_id: Optional[str] = Field(default=UNSET, alias="versionId")
    """The policy version ID."""

    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")
    """Specifies whether the policy version is the default."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")
    """The date and time the policy was created."""


class PolicyVersionDict(TypedDict):
    version_id: NotRequired[str]
    is_default_version: NotRequired[bool]
    create_date: NotRequired[RFC3339DateTime]
