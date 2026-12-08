from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution_state import JobExecutionState, JobExecutionStateDict


class UpdateJobExecutionResponse(SdkBaseModel):
    execution_state: Optional[JobExecutionState] = Field(default=UNSET, alias="executionState")
    job_document: Optional[str] = Field(default=UNSET, alias="jobDocument")
    """The contents of the Job Documents."""


class UpdateJobExecutionResponseDict(TypedDict):
    execution_state: NotRequired[JobExecutionStateDict]
    job_document: NotRequired[str]
