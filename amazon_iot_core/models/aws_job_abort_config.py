from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aws_job_abort_criteria import AwsJobAbortCriteria, AwsJobAbortCriteriaDict


class AwsJobAbortConfig(SdkBaseModel):
    abort_criteria_list: list[AwsJobAbortCriteria] = Field(alias="abortCriteriaList")
    """The list of criteria that determine when and how to abort the job."""


class AwsJobAbortConfigDict(TypedDict):
    abort_criteria_list: list[AwsJobAbortCriteriaDict]
