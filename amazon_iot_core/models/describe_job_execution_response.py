from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution import JobExecution, JobExecutionDict


class DescribeJobExecutionResponse(SdkBaseModel):
    execution: Optional[JobExecution] = UNSET


class DescribeJobExecutionResponseDict(TypedDict):
    execution: NotRequired[JobExecutionDict]
