from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_target import SecurityProfileTarget, SecurityProfileTargetDict


class ListTargetsForSecurityProfileResponse(SdkBaseModel):
    security_profile_targets: Optional[list[SecurityProfileTarget]] = Field(
        default=UNSET, alias="securityProfileTargets"
    )
    """The thing groups to which the security profile is attached."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListTargetsForSecurityProfileResponseDict(TypedDict):
    security_profile_targets: NotRequired[list[SecurityProfileTargetDict]]
    next_token: NotRequired[str]
