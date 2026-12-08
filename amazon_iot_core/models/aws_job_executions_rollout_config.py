from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_job_exponential_rollout_rate import AwsJobExponentialRolloutRate, AwsJobExponentialRolloutRateDict


class AwsJobExecutionsRolloutConfig(SdkBaseModel):
    maximum_per_minute: Optional[int] = Field(default=UNSET, alias="maximumPerMinute")
    """The maximum number of OTA update job executions started per minute."""

    exponential_rate: Optional[AwsJobExponentialRolloutRate] = Field(default=UNSET, alias="exponentialRate")


class AwsJobExecutionsRolloutConfigDict(TypedDict):
    maximum_per_minute: NotRequired[int]
    exponential_rate: NotRequired[AwsJobExponentialRolloutRateDict]
