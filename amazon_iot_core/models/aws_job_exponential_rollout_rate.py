from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aws_job_rate_increase_criteria import AwsJobRateIncreaseCriteria, AwsJobRateIncreaseCriteriaDict


class AwsJobExponentialRolloutRate(SdkBaseModel):
    base_rate_per_minute: int = Field(alias="baseRatePerMinute")
    """The minimum number of things that will be notified of a pending job, per minute, at the start of the job rollout.
    This is the initial rate of the rollout."""

    increment_factor: float = Field(alias="incrementFactor")
    """The rate of increase for a job rollout. The number of things notified is multiplied by this factor."""

    rate_increase_criteria: AwsJobRateIncreaseCriteria = Field(alias="rateIncreaseCriteria")


class AwsJobExponentialRolloutRateDict(TypedDict):
    base_rate_per_minute: int
    increment_factor: float
    rate_increase_criteria: AwsJobRateIncreaseCriteriaDict
