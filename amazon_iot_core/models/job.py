from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .abort_config import AbortConfig, AbortConfigDict
from .enums.status_job import StatusJobOrStr
from .enums.target_selection import TargetSelectionOrStr
from .job_executions_retry_config import JobExecutionsRetryConfig, JobExecutionsRetryConfigDict
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .job_process_details import JobProcessDetails, JobProcessDetailsDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .scheduled_job_rollout import ScheduledJobRollout, ScheduledJobRolloutDict
from .scheduling_config import SchedulingConfig, SchedulingConfigDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class Job(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """An ARN identifying the job with format "arn:aws:iot:region:account:job/jobId"."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier you assigned to this job when it was created."""

    target_selection: Optional[TargetSelectionOrStr] = Field(default=UNSET, alias="targetSelection")
    """Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all those things specified
    as targets have completed the job (SNAPSHOT). If continuous, the job may also be run on a thing when a change is
    detected in a target. For example, a job will run on a device when the thing representing the device is added to a
    target group, even after the job was completed by all things originally in the group. We recommend that you use
    continuous jobs instead of snapshot jobs for dynamic thing group targets. By using continuous jobs, devices that
    join the group receive the job ex"""

    status: Optional[StatusJobOrStr] = UNSET
    """The status of the job, one of IN_PROGRESS, CANCELED, DELETION_IN_PROGRESS or COMPLETED."""

    force_canceled: Optional[bool] = Field(default=UNSET, alias="forceCanceled")
    """Will be true if the job was canceled with the optional force parameter set to true."""

    reason_code: Optional[str] = Field(default=UNSET, alias="reasonCode")
    """If the job was updated, provides the reason code for the update."""

    comment: Optional[str] = UNSET
    """If the job was updated, describes the reason for the update."""

    targets: Optional[list[str]] = UNSET
    """A list of IoT things and thing groups to which the job should be sent."""

    description: Optional[str] = UNSET
    """A short text description of the job."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    abort_config: Optional[AbortConfig] = Field(default=UNSET, alias="abortConfig")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time, in seconds since the epoch, when the job was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time, in seconds since the epoch, when the job was last updated."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    """The time, in seconds since the epoch, when the job was completed."""

    job_process_details: Optional[JobProcessDetails] = Field(default=UNSET, alias="jobProcessDetails")
    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    namespace_id: Optional[str] = Field(default=UNSET, alias="namespaceId")
    """The namespace used to indicate that a job is a customer-managed job. When you specify a value for this parameter,
    Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.
    $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The namespaceId feature is only supported by IoT
    Greengrass at this time. For more information, see Setting up IoT Greengrass core devices."""

    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    """The ARN of the job template used to create the job."""

    job_executions_retry_config: Optional[JobExecutionsRetryConfig] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )
    document_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="documentParameters")
    """A key-value map that pairs the patterns that need to be replaced in a managed template job document schema. You
    can use the description of each key as a guidance to specify the inputs during runtime when creating a job.
    documentParameters can only be used when creating jobs from Amazon Web Services managed templates. This parameter
    can't be used with custom job templates or to create jobs from them."""

    is_concurrent: Optional[bool] = Field(default=UNSET, alias="isConcurrent")
    """Indicates whether a job is concurrent. Will be true when a job is rolling out new job executions or canceling
    previously created executions, otherwise false."""

    scheduling_config: Optional[SchedulingConfig] = Field(default=UNSET, alias="schedulingConfig")
    scheduled_job_rollouts: Optional[list[ScheduledJobRollout]] = Field(default=UNSET, alias="scheduledJobRollouts")
    """Displays the next seven maintenance window occurrences and their start times."""

    destination_package_versions: Optional[list[str]] = Field(default=UNSET, alias="destinationPackageVersions")
    """The package version Amazon Resource Names (ARNs) that are installed on the device when the job successfully
    completes. The package version must be in either the Published or Deprecated state when the job deploys. For more
    information, see Package version lifecycle.The package version must be in either the Published or Deprecated state
    when the job deploys. For more information, see Package version lifecycle. Note:The following Length Constraints
    relates to a single ARN. Up to 25 package version ARNs are allowed."""


class JobDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    target_selection: NotRequired[TargetSelectionOrStr]
    status: NotRequired[StatusJobOrStr]
    force_canceled: NotRequired[bool]
    reason_code: NotRequired[str]
    comment: NotRequired[str]
    targets: NotRequired[list[str]]
    description: NotRequired[str]
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigDict]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    job_process_details: NotRequired[JobProcessDetailsDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    namespace_id: NotRequired[str]
    job_template_arn: NotRequired[str]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigDict]
    document_parameters: NotRequired[dict[str, str]]
    is_concurrent: NotRequired[bool]
    scheduling_config: NotRequired[SchedulingConfigDict]
    scheduled_job_rollouts: NotRequired[list[ScheduledJobRolloutDict]]
    destination_package_versions: NotRequired[list[str]]
