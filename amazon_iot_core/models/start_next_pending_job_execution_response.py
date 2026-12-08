from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_jobs_iot_job_execution import DataJobsIotJobExecution, DataJobsIotJobExecutionDict


class StartNextPendingJobExecutionResponse(SdkBaseModel):
    execution: Optional[DataJobsIotJobExecution] = UNSET


class StartNextPendingJobExecutionResponseDict(TypedDict):
    execution: NotRequired[DataJobsIotJobExecutionDict]
