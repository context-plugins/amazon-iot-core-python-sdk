from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_account_info_with_fingerprint import (
    SidewalkAccountInfoWithFingerprint,
    SidewalkAccountInfoWithFingerprintDict,
)


class ListPartnerAccountsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    sidewalk: Optional[list[SidewalkAccountInfoWithFingerprint]] = Field(default=UNSET, alias="Sidewalk")
    """The Sidewalk account credentials."""


class ListPartnerAccountsResponseDict(TypedDict):
    next_token: NotRequired[str]
    sidewalk: NotRequired[list[SidewalkAccountInfoWithFingerprintDict]]
