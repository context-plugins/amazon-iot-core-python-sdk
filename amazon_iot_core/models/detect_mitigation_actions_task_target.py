from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectMitigationActionsTaskTarget(SdkBaseModel):
    violation_ids: Optional[list[str]] = Field(default=UNSET, alias="violationIds")
    """The unique identifiers of the violations."""

    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    """The name of the security profile."""

    behavior_name: Optional[str] = Field(default=UNSET, alias="behaviorName")
    """The name of the behavior."""


class DetectMitigationActionsTaskTargetDict(TypedDict):
    violation_ids: NotRequired[list[str]]
    security_profile_name: NotRequired[str]
    behavior_name: NotRequired[str]
