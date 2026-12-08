from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_account_info import SidewalkAccountInfo, SidewalkAccountInfoDict


class AssociateAwsAccountWithPartnerAccountResponse(SdkBaseModel):
    sidewalk: Optional[SidewalkAccountInfo] = Field(default=UNSET, alias="Sidewalk")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""


class AssociateAwsAccountWithPartnerAccountResponseDict(TypedDict):
    sidewalk: NotRequired[SidewalkAccountInfoDict]
    arn: NotRequired[str]
