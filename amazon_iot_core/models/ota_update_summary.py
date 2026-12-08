from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class OtaUpdateSummary(SdkBaseModel):
    ota_update_id: Optional[str] = Field(default=UNSET, alias="otaUpdateId")
    """The OTA update ID."""

    ota_update_arn: Optional[str] = Field(default=UNSET, alias="otaUpdateArn")
    """The OTA update ARN."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when the OTA update was created."""


class OtaUpdateSummaryDict(TypedDict):
    ota_update_id: NotRequired[str]
    ota_update_arn: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
