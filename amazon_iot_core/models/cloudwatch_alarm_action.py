from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudwatchAlarmAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The IAM role that allows access to the CloudWatch alarm."""

    alarm_name: str = Field(alias="alarmName")
    """The CloudWatch alarm name."""

    state_reason: str = Field(alias="stateReason")
    """The reason for the alarm change."""

    state_value: str = Field(alias="stateValue")
    """The value of the alarm state. Acceptable values are: OK, ALARM, INSUFFICIENT_DATA."""


class CloudwatchAlarmActionDict(TypedDict):
    role_arn: str
    alarm_name: str
    state_reason: str
    state_value: str
