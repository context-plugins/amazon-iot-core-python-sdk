from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .abort_config import AbortConfig, AbortConfigDict
from .job_executions_retry_config import JobExecutionsRetryConfig, JobExecutionsRetryConfigDict
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .maintenance_window import MaintenanceWindow, MaintenanceWindowDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class DescribeJobTemplateResponse(SdkBaseModel):
    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    """The ARN of the job template."""

    job_template_id: Optional[str] = Field(default=UNSET, alias="jobTemplateId")
    """The unique identifier of the job template."""

    description: Optional[str] = UNSET
    """A description of the job template."""

    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    """An S3 link to the job document."""

    document: Optional[str] = UNSET
    """The job document."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time, in seconds since the epoch, when the job template was created."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    abort_config: Optional[AbortConfig] = Field(default=UNSET, alias="abortConfig")
    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    job_executions_retry_config: Optional[JobExecutionsRetryConfig] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )
    maintenance_windows: Optional[list[MaintenanceWindow]] = Field(default=UNSET, alias="maintenanceWindows")
    """Allows you to configure an optional maintenance window for the rollout of a job document to all devices in the
    target group for a job."""

    destination_package_versions: Optional[list[str]] = Field(default=UNSET, alias="destinationPackageVersions")
    """The package version Amazon Resource Names (ARNs) that are installed on the device when the job successfully
    completes. The package version must be in either the Published or Deprecated state when the job deploys. For more
    information, see Package version lifecycle. Note:The following Length Constraints relates to a single ARN. Up to 25
    package version ARNs are allowed."""


class DescribeJobTemplateResponseDict(TypedDict):
    job_template_arn: NotRequired[str]
    job_template_id: NotRequired[str]
    description: NotRequired[str]
    document_source: NotRequired[str]
    document: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigDict]
    maintenance_windows: NotRequired[list[MaintenanceWindowDict]]
    destination_package_versions: NotRequired[list[str]]
