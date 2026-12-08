from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .behavior_model_training_summary import BehaviorModelTrainingSummary, BehaviorModelTrainingSummaryDict


class GetBehaviorModelTrainingSummariesResponse(SdkBaseModel):
    summaries: Optional[list[BehaviorModelTrainingSummary]] = UNSET
    """A list of all ML Detect behaviors and their model status for a given Security Profile."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class GetBehaviorModelTrainingSummariesResponseDict(TypedDict):
    summaries: NotRequired[list[BehaviorModelTrainingSummaryDict]]
    next_token: NotRequired[str]
