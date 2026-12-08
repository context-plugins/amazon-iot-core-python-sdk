from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_identifier import SecurityProfileIdentifier, SecurityProfileIdentifierDict
from .security_profile_target import SecurityProfileTarget, SecurityProfileTargetDict


class SecurityProfileTargetMapping(SdkBaseModel):
    security_profile_identifier: Optional[SecurityProfileIdentifier] = Field(
        default=UNSET, alias="securityProfileIdentifier"
    )
    target: Optional[SecurityProfileTarget] = UNSET


class SecurityProfileTargetMappingDict(TypedDict):
    security_profile_identifier: NotRequired[SecurityProfileIdentifierDict]
    target: NotRequired[SecurityProfileTargetDict]
