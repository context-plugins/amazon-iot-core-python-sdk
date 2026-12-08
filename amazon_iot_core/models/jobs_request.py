from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abort_config import AbortConfig, AbortConfigDict
from .enums.target_selection_variant_zqvbmz import TargetSelectionVariantZqvbmzOrStr
from .job_executions_retry_config import JobExecutionsRetryConfig, JobExecutionsRetryConfigDict
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .scheduling_config import SchedulingConfig, SchedulingConfigDict
from .tag_model import TagModel, TagModelDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class JobsRequest(SdkBaseModel):
    targets: list[str]
    """A list of things and thing groups to which the job should be sent."""

    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    """An S3 link, or S3 object URL, to the job document. The link is an Amazon S3 object URL and is required if you
    don't specify a value for document. For example, --document-source
    https://s3.region-code.amazonaws.com/example-firmware/device-firmware.1.0 For more information, see Methods for
    accessing a bucket."""

    document: Optional[str] = UNSET
    """The job document. Required if you don't specify a value for documentSource."""

    description: Optional[str] = UNSET
    """A short text description of the job."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    target_selection: Optional[TargetSelectionVariantZqvbmzOrStr] = Field(default=UNSET, alias="targetSelection")
    """Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all those things specified
    as targets have completed the job (SNAPSHOT). If continuous, the job may also be run on a thing when a change is
    detected in a target. For example, a job will run on a thing when the thing is added to a target group, even after
    the job was completed by all things originally in the group. We recommend that you use continuous jobs instead of
    snapshot jobs for dynamic thing group targets. By using continuous jobs, devices that join the group receive the job
    execution even after the jo"""

    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    abort_config: Optional[AbortConfig] = Field(default=UNSET, alias="abortConfig")
    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the job."""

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
    """Parameters of an Amazon Web Services managed template that you can specify to create the job document.
    documentParameters can only be used when creating jobs from Amazon Web Services managed templates. This parameter
    can't be used with custom job templates or to create jobs from them."""

    scheduling_config: Optional[SchedulingConfig] = Field(default=UNSET, alias="schedulingConfig")
    destination_package_versions: Optional[list[str]] = Field(default=UNSET, alias="destinationPackageVersions")
    """The package version Amazon Resource Names (ARNs) that are installed on the device when the job successfully
    completes. The package version must be in either the Published or Deprecated state when the job deploys. For more
    information, see Package version lifecycle. Note:The following Length Constraints relates to a single ARN. Up to 25
    package version ARNs are allowed."""


class JobsRequestDict(TypedDict):
    targets: list[str]
    document_source: NotRequired[str]
    document: NotRequired[str]
    description: NotRequired[str]
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    target_selection: NotRequired[TargetSelectionVariantZqvbmzOrStr]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    tags: NotRequired[list[TagModelDict]]
    namespace_id: NotRequired[str]
    job_template_arn: NotRequired[str]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigDict]
    document_parameters: NotRequired[dict[str, str]]
    scheduling_config: NotRequired[SchedulingConfigDict]
    destination_package_versions: NotRequired[list[str]]
