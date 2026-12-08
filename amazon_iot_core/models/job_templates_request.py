from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abort_config import AbortConfig, AbortConfigDict
from .job_executions_retry_config import JobExecutionsRetryConfig, JobExecutionsRetryConfigDict
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .maintenance_window import MaintenanceWindow, MaintenanceWindowDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .tag_model import TagModel, TagModelDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class JobTemplatesRequest(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The ARN of the job to use as the basis for the job template."""

    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    """An S3 link, or S3 object URL, to the job document. The link is an Amazon S3 object URL and is required if you
    don't specify a value for document. For example, --document-source
    https://s3.region-code.amazonaws.com/example-firmware/device-firmware.1.0 For more information, see Methods for
    accessing a bucket."""

    document: Optional[str] = UNSET
    """The job document. Required if you don't specify a value for documentSource."""

    description: str
    """A description of the job document."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    abort_config: Optional[AbortConfig] = Field(default=UNSET, alias="abortConfig")
    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the job template."""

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


class JobTemplatesRequestDict(TypedDict):
    job_arn: NotRequired[str]
    document_source: NotRequired[str]
    document: NotRequired[str]
    description: str
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    tags: NotRequired[list[TagModelDict]]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigDict]
    maintenance_windows: NotRequired[list[MaintenanceWindowDict]]
    destination_package_versions: NotRequired[list[str]]
