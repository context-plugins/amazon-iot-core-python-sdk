from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abort_config import AbortConfig, AbortConfigDict
from .job_executions_retry_config import JobExecutionsRetryConfig, JobExecutionsRetryConfigDict
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class JobsRequestUpdateJob(SdkBaseModel):
    description: Optional[str] = UNSET
    """A short text description of the job."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    abort_config: Optional[AbortConfig] = Field(default=UNSET, alias="abortConfig")
    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    job_executions_retry_config: Optional[JobExecutionsRetryConfig] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )


class JobsRequestUpdateJobDict(TypedDict):
    description: NotRequired[str]
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigDict]
