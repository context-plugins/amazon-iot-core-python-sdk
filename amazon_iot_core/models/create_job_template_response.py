from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateJobTemplateResponse(SdkBaseModel):
    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    """The ARN of the job template."""

    job_template_id: Optional[str] = Field(default=UNSET, alias="jobTemplateId")
    """The unique identifier of the job template."""


class CreateJobTemplateResponseDict(TypedDict):
    job_template_arn: NotRequired[str]
    job_template_id: NotRequired[str]
