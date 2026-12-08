from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_target_mapping import SecurityProfileTargetMapping, SecurityProfileTargetMappingDict


class ListSecurityProfilesForTargetResponse(SdkBaseModel):
    security_profile_target_mappings: Optional[list[SecurityProfileTargetMapping]] = Field(
        default=UNSET, alias="securityProfileTargetMappings"
    )
    """A list of security profiles and their associated targets."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListSecurityProfilesForTargetResponseDict(TypedDict):
    security_profile_target_mappings: NotRequired[list[SecurityProfileTargetMappingDict]]
    next_token: NotRequired[str]
