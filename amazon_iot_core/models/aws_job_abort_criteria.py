from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.failure_type import FailureTypeOrStr


class AwsJobAbortCriteria(SdkBaseModel):
    failure_type: FailureTypeOrStr = Field(alias="failureType")
    """The type of job execution failures that can initiate a job abort."""

    action: Literal["CANCEL"] = "CANCEL"
    """The type of job action to take to initiate the job abort."""

    threshold_percentage: float = Field(alias="thresholdPercentage")
    """The minimum percentage of job execution failures that must occur to initiate the job abort. Amazon Web Services
    IoT Core supports up to two digits after the decimal (for example, 10.9 and 10.99, but not 10.999)."""

    min_number_of_executed_things: int = Field(alias="minNumberOfExecutedThings")
    """The minimum number of things which must receive job execution notifications before the job can be aborted."""


class AwsJobAbortCriteriaDict(TypedDict):
    failure_type: FailureTypeOrStr
    action: Literal["CANCEL"]
    threshold_percentage: float
    min_number_of_executed_things: int
