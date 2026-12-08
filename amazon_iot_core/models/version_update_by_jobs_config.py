from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VersionUpdateByJobsConfig(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Indicates whether the Job is enabled or not."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the role that grants permission to the IoT jobs service to update the reserved
    named shadow when the job successfully completes."""


class VersionUpdateByJobsConfigDict(TypedDict):
    enabled: NotRequired[bool]
    role_arn: NotRequired[str]
