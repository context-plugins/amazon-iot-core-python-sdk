from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_identifier import SecurityProfileIdentifier, SecurityProfileIdentifierDict


class ListSecurityProfilesResponse(SdkBaseModel):
    security_profile_identifiers: Optional[list[SecurityProfileIdentifier]] = Field(
        default=UNSET, alias="securityProfileIdentifiers"
    )
    """A list of security profile identifiers (names and ARNs)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListSecurityProfilesResponseDict(TypedDict):
    security_profile_identifiers: NotRequired[list[SecurityProfileIdentifierDict]]
    next_token: NotRequired[str]
