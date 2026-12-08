from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .retry_criteria import RetryCriteria, RetryCriteriaDict


class JobExecutionsRetryConfig(SdkBaseModel):
    criteria_list: list[RetryCriteria] = Field(alias="criteriaList")
    """The list of criteria that determines how many retries are allowed for each failure type for a job."""


class JobExecutionsRetryConfigDict(TypedDict):
    criteria_list: list[RetryCriteriaDict]
