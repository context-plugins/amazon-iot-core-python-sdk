from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RateIncreaseCriteria(SdkBaseModel):
    number_of_notified_things: Optional[int] = Field(default=UNSET, alias="numberOfNotifiedThings")
    """The threshold for number of notified things that will initiate the increase in rate of rollout."""

    number_of_succeeded_things: Optional[int] = Field(default=UNSET, alias="numberOfSucceededThings")
    """The threshold for number of succeeded things that will initiate the increase in rate of rollout."""


class RateIncreaseCriteriaDict(TypedDict):
    number_of_notified_things: NotRequired[int]
    number_of_succeeded_things: NotRequired[int]
