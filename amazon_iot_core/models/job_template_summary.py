from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class JobTemplateSummary(SdkBaseModel):
    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    """The ARN of the job template."""

    job_template_id: Optional[str] = Field(default=UNSET, alias="jobTemplateId")
    """The unique identifier of the job template."""

    description: Optional[str] = UNSET
    """A description of the job template."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time, in seconds since the epoch, when the job template was created."""


class JobTemplateSummaryDict(TypedDict):
    job_template_arn: NotRequired[str]
    job_template_id: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
