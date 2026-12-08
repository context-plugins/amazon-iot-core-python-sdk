from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .aws_job_executions_rollout_config import AwsJobExecutionsRolloutConfig, AwsJobExecutionsRolloutConfigDict
from .aws_job_presigned_url_config import AwsJobPresignedUrlConfig, AwsJobPresignedUrlConfigDict
from .enums.ota_update_status_ota_update_info import OtaUpdateStatusOtaUpdateInfoOrStr
from .enums.protocol import ProtocolOrStr
from .enums.target_selection_aws_io_t_ota_updates_api import TargetSelectionAwsIoTOtaUpdatesApiOrStr
from .error_info import ErrorInfo, ErrorInfoDict
from .ota_update_file import OtaUpdateFile, OtaUpdateFileDict


class OtaUpdateInfo(SdkBaseModel):
    ota_update_id: Optional[str] = Field(default=UNSET, alias="otaUpdateId")
    """The OTA update ID."""

    ota_update_arn: Optional[str] = Field(default=UNSET, alias="otaUpdateArn")
    """The OTA update ARN."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when the OTA update was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date when the OTA update was last updated."""

    description: Optional[str] = UNSET
    """A description of the OTA update."""

    targets: Optional[list[str]] = UNSET
    """The targets of the OTA update."""

    protocols: Optional[list[ProtocolOrStr]] = UNSET
    """The protocol used to transfer the OTA update image. Valid values are [HTTP], [MQTT], [HTTP, MQTT]. When both HTTP
    and MQTT are specified, the target device can choose the protocol."""

    aws_job_executions_rollout_config: Optional[AwsJobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="awsJobExecutionsRolloutConfig"
    )
    aws_job_presigned_url_config: Optional[AwsJobPresignedUrlConfig] = Field(
        default=UNSET, alias="awsJobPresignedUrlConfig"
    )
    target_selection: Optional[TargetSelectionAwsIoTOtaUpdatesApiOrStr] = Field(default=UNSET, alias="targetSelection")
    """Specifies whether the OTA update will continue to run (CONTINUOUS), or will be complete after all those things
    specified as targets have completed the OTA update (SNAPSHOT). If continuous, the OTA update may also be run on a
    thing when a change is detected in a target. For example, an OTA update will run on a thing when the thing is added
    to a target group, even after the OTA update was completed by all things originally in the group."""

    ota_update_files: Optional[list[OtaUpdateFile]] = Field(default=UNSET, alias="otaUpdateFiles")
    """A list of files associated with the OTA update."""

    ota_update_status: Optional[OtaUpdateStatusOtaUpdateInfoOrStr] = Field(default=UNSET, alias="otaUpdateStatus")
    """The status of the OTA update."""

    aws_iot_job_id: Optional[str] = Field(default=UNSET, alias="awsIotJobId")
    """The IoT job ID associated with the OTA update."""

    aws_iot_job_arn: Optional[str] = Field(default=UNSET, alias="awsIotJobArn")
    """The IoT job ARN associated with the OTA update."""

    error_info: Optional[ErrorInfo] = Field(default=UNSET, alias="errorInfo")
    additional_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="additionalParameters")
    """A collection of name/value pairs"""


class OtaUpdateInfoDict(TypedDict):
    ota_update_id: NotRequired[str]
    ota_update_arn: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    targets: NotRequired[list[str]]
    protocols: NotRequired[list[ProtocolOrStr]]
    aws_job_executions_rollout_config: NotRequired[AwsJobExecutionsRolloutConfigDict]
    aws_job_presigned_url_config: NotRequired[AwsJobPresignedUrlConfigDict]
    target_selection: NotRequired[TargetSelectionAwsIoTOtaUpdatesApiOrStr]
    ota_update_files: NotRequired[list[OtaUpdateFileDict]]
    ota_update_status: NotRequired[OtaUpdateStatusOtaUpdateInfoOrStr]
    aws_iot_job_id: NotRequired[str]
    aws_iot_job_arn: NotRequired[str]
    error_info: NotRequired[ErrorInfoDict]
    additional_parameters: NotRequired[dict[str, str]]
