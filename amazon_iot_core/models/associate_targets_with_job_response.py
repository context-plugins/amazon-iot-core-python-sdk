from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateTargetsWithJobResponse(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """An ARN identifying the job."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier you assigned to this job when it was created."""

    description: Optional[str] = UNSET
    """A short text description of the job."""


class AssociateTargetsWithJobResponseDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    description: NotRequired[str]
