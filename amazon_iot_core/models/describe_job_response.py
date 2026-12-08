from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job import Job, JobDict


class DescribeJobResponse(SdkBaseModel):
    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    """An S3 link to the job document."""

    job: Optional[Job] = UNSET


class DescribeJobResponseDict(TypedDict):
    document_source: NotRequired[str]
    job: NotRequired[JobDict]
