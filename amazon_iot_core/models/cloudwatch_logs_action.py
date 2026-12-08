from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudwatchLogsAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The IAM role that allows access to the CloudWatch log."""

    log_group_name: str = Field(alias="logGroupName")
    """The CloudWatch log group to which the action sends data."""

    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")
    """Indicates whether batches of log records will be extracted and uploaded into CloudWatch. Values include true or
    false (default)."""


class CloudwatchLogsActionDict(TypedDict):
    role_arn: str
    log_group_name: str
    batch_mode: NotRequired[bool]
