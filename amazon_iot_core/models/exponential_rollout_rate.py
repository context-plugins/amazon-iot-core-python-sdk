from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rate_increase_criteria import RateIncreaseCriteria, RateIncreaseCriteriaDict


class ExponentialRolloutRate(SdkBaseModel):
    base_rate_per_minute: int = Field(alias="baseRatePerMinute")
    """The minimum number of things that will be notified of a pending job, per minute at the start of job rollout. This
    parameter allows you to define the initial rate of rollout."""

    increment_factor: float = Field(alias="incrementFactor")
    """The exponential factor to increase the rate of rollout for a job. Amazon Web Services IoT Core supports up to one
    digit after the decimal (for example, 1.5, but not 1.55)."""

    rate_increase_criteria: RateIncreaseCriteria = Field(alias="rateIncreaseCriteria")


class ExponentialRolloutRateDict(TypedDict):
    base_rate_per_minute: int
    increment_factor: float
    rate_increase_criteria: RateIncreaseCriteriaDict
