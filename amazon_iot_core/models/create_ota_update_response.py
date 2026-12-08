from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ota_update_status import OtaUpdateStatusOrStr


class CreateOtaUpdateResponse(SdkBaseModel):
    ota_update_id: Optional[str] = Field(default=UNSET, alias="otaUpdateId")
    """The OTA update ID."""

    aws_iot_job_id: Optional[str] = Field(default=UNSET, alias="awsIotJobId")
    """The IoT job ID associated with the OTA update."""

    ota_update_arn: Optional[str] = Field(default=UNSET, alias="otaUpdateArn")
    """The OTA update ARN."""

    aws_iot_job_arn: Optional[str] = Field(default=UNSET, alias="awsIotJobArn")
    """The IoT job ARN associated with the OTA update."""

    ota_update_status: Optional[OtaUpdateStatusOrStr] = Field(default=UNSET, alias="otaUpdateStatus")
    """The OTA update status."""


class CreateOtaUpdateResponseDict(TypedDict):
    ota_update_id: NotRequired[str]
    aws_iot_job_id: NotRequired[str]
    ota_update_arn: NotRequired[str]
    aws_iot_job_arn: NotRequired[str]
    ota_update_status: NotRequired[OtaUpdateStatusOrStr]
