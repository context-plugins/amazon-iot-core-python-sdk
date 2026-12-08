from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.failure_type_retry_criteria import FailureTypeRetryCriteriaOrStr


class RetryCriteria(SdkBaseModel):
    failure_type: FailureTypeRetryCriteriaOrStr = Field(alias="failureType")
    """The type of job execution failures that can initiate a job retry."""

    number_of_retries: int = Field(alias="numberOfRetries")
    """The number of retries allowed for a failure type for the job."""


class RetryCriteriaDict(TypedDict):
    failure_type: FailureTypeRetryCriteriaOrStr
    number_of_retries: int
