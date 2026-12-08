from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sidewalk_update_account import SidewalkUpdateAccount, SidewalkUpdateAccountDict


class PartnerAccountsRequestUpdatePartnerAccount(SdkBaseModel):
    sidewalk: SidewalkUpdateAccount = Field(alias="Sidewalk")


class PartnerAccountsRequestUpdatePartnerAccountDict(TypedDict):
    sidewalk: SidewalkUpdateAccountDict
