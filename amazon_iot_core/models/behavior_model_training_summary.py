from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.model_status import ModelStatusOrStr


class BehaviorModelTrainingSummary(SdkBaseModel):
    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    """The name of the security profile."""

    behavior_name: Optional[str] = Field(default=UNSET, alias="behaviorName")
    """The name of the behavior."""

    training_data_collection_start_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="trainingDataCollectionStartDate"
    )
    """The date a training model started collecting data."""

    model_status: Optional[ModelStatusOrStr] = Field(default=UNSET, alias="modelStatus")
    """The status of the behavior model."""

    datapoints_collection_percentage: Optional[float] = Field(default=UNSET, alias="datapointsCollectionPercentage")
    """The percentage of datapoints collected."""

    last_model_refresh_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModelRefreshDate")
    """The date the model was last refreshed."""


class BehaviorModelTrainingSummaryDict(TypedDict):
    security_profile_name: NotRequired[str]
    behavior_name: NotRequired[str]
    training_data_collection_start_date: NotRequired[RFC3339DateTime]
    model_status: NotRequired[ModelStatusOrStr]
    datapoints_collection_percentage: NotRequired[float]
    last_model_refresh_date: NotRequired[RFC3339DateTime]
