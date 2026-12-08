from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exponential_rollout_rate import ExponentialRolloutRate, ExponentialRolloutRateDict


class JobExecutionsRolloutConfig(SdkBaseModel):
    maximum_per_minute: Optional[int] = Field(default=UNSET, alias="maximumPerMinute")
    """The maximum number of things that will be notified of a pending job, per minute. This parameter allows you to
    create a staged rollout."""

    exponential_rate: Optional[ExponentialRolloutRate] = Field(default=UNSET, alias="exponentialRate")


class JobExecutionsRolloutConfigDict(TypedDict):
    maximum_per_minute: NotRequired[int]
    exponential_rate: NotRequired[ExponentialRolloutRateDict]
