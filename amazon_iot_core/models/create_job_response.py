from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateJobResponse(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The job ARN."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier you assigned to this job."""

    description: Optional[str] = UNSET
    """The job description."""


class CreateJobResponseDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    description: NotRequired[str]
