from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_account_info_with_fingerprint import (
    SidewalkAccountInfoWithFingerprint,
    SidewalkAccountInfoWithFingerprintDict,
)


class GetPartnerAccountResponse(SdkBaseModel):
    sidewalk: Optional[SidewalkAccountInfoWithFingerprint] = Field(default=UNSET, alias="Sidewalk")
    account_linked: Optional[bool] = Field(default=UNSET, alias="AccountLinked")
    """Whether the partner account is linked to the AWS account."""


class GetPartnerAccountResponseDict(TypedDict):
    sidewalk: NotRequired[SidewalkAccountInfoWithFingerprintDict]
    account_linked: NotRequired[bool]
