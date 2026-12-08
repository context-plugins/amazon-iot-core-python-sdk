from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ota_update_info import OtaUpdateInfo, OtaUpdateInfoDict


class GetOtaUpdateResponse(SdkBaseModel):
    ota_update_info: Optional[OtaUpdateInfo] = Field(default=UNSET, alias="otaUpdateInfo")


class GetOtaUpdateResponseDict(TypedDict):
    ota_update_info: NotRequired[OtaUpdateInfoDict]
