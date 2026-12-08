from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_job_abort_config import AwsJobAbortConfig, AwsJobAbortConfigDict
from .aws_job_executions_rollout_config import AwsJobExecutionsRolloutConfig, AwsJobExecutionsRolloutConfigDict
from .aws_job_presigned_url_config import AwsJobPresignedUrlConfig, AwsJobPresignedUrlConfigDict
from .aws_job_timeout_config import AwsJobTimeoutConfig, AwsJobTimeoutConfigDict
from .enums.protocol import ProtocolOrStr
from .enums.target_selection_ota_updates_request import TargetSelectionOtaUpdatesRequestOrStr
from .ota_update_file import OtaUpdateFile, OtaUpdateFileDict
from .tag_model import TagModel, TagModelDict


class OtaUpdatesRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the OTA update."""

    targets: list[str]
    """The devices targeted to receive OTA updates."""

    protocols: Optional[list[ProtocolOrStr]] = UNSET
    """The protocol used to transfer the OTA update image. Valid values are [HTTP], [MQTT], [HTTP, MQTT]. When both HTTP
    and MQTT are specified, the target device can choose the protocol."""

    target_selection: Optional[TargetSelectionOtaUpdatesRequestOrStr] = Field(default=UNSET, alias="targetSelection")
    """Specifies whether the update will continue to run (CONTINUOUS), or will be complete after all the things
    specified as targets have completed the update (SNAPSHOT). If continuous, the update may also be run on a thing when
    a change is detected in a target. For example, an update will run on a thing when the thing is added to a target
    group, even after the update was completed by all things originally in the group. Valid values: CONTINUOUS |
    SNAPSHOT."""

    aws_job_executions_rollout_config: Optional[AwsJobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="awsJobExecutionsRolloutConfig"
    )
    aws_job_presigned_url_config: Optional[AwsJobPresignedUrlConfig] = Field(
        default=UNSET, alias="awsJobPresignedUrlConfig"
    )
    aws_job_abort_config: Optional[AwsJobAbortConfig] = Field(default=UNSET, alias="awsJobAbortConfig")
    aws_job_timeout_config: Optional[AwsJobTimeoutConfig] = Field(default=UNSET, alias="awsJobTimeoutConfig")
    files: list[OtaUpdateFile]
    """The files to be streamed by the OTA update."""

    role_arn: str = Field(alias="roleArn")
    """The IAM role that grants Amazon Web Services IoT Core access to the Amazon S3, IoT jobs and Amazon Web Services
    Code Signing resources to create an OTA update job."""

    additional_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="additionalParameters")
    """A list of additional OTA update parameters, which are name-value pairs. They won't be sent to devices as a part
    of the Job document."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage updates."""


class OtaUpdatesRequestDict(TypedDict):
    description: NotRequired[str]
    targets: list[str]
    protocols: NotRequired[list[ProtocolOrStr]]
    target_selection: NotRequired[TargetSelectionOtaUpdatesRequestOrStr]
    aws_job_executions_rollout_config: NotRequired[AwsJobExecutionsRolloutConfigDict]
    aws_job_presigned_url_config: NotRequired[AwsJobPresignedUrlConfigDict]
    aws_job_abort_config: NotRequired[AwsJobAbortConfigDict]
    aws_job_timeout_config: NotRequired[AwsJobTimeoutConfigDict]
    files: list[OtaUpdateFileDict]
    role_arn: str
    additional_parameters: NotRequired[dict[str, str]]
    tags: NotRequired[list[TagModelDict]]
