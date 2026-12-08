from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsJobRateIncreaseCriteria(SdkBaseModel):
    number_of_notified_things: Optional[int] = Field(default=UNSET, alias="numberOfNotifiedThings")
    """When this number of things have been notified, it will initiate an increase in the rollout rate."""

    number_of_succeeded_things: Optional[int] = Field(default=UNSET, alias="numberOfSucceededThings")
    """When this number of things have succeeded in their job execution, it will initiate an increase in the rollout
    rate."""


class AwsJobRateIncreaseCriteriaDict(TypedDict):
    number_of_notified_things: NotRequired[int]
    number_of_succeeded_things: NotRequired[int]
