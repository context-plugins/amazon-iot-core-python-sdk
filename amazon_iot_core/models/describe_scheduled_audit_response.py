from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_of_week import DayOfWeekOrStr
from .enums.frequency import FrequencyOrStr


class DescribeScheduledAuditResponse(SdkBaseModel):
    frequency: Optional[FrequencyOrStr] = UNSET
    """How often the scheduled audit takes place, either one of DAILY, WEEKLY, BIWEEKLY, or MONTHLY. The start time of
    each audit is determined by the system."""

    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    """The day of the month on which the scheduled audit takes place. This is will be 1 through 31 or LAST. If days
    29-31 are specified, and the month does not have that many days, the audit takes place on the LAST day of the
    month."""

    day_of_week: Optional[DayOfWeekOrStr] = Field(default=UNSET, alias="dayOfWeek")
    """The day of the week on which the scheduled audit takes place, either one of SUN, MON, TUE, WED, THU, FRI, or
    SAT."""

    target_check_names: Optional[list[str]] = Field(default=UNSET, alias="targetCheckNames")
    """Which checks are performed during the scheduled audit. Checks must be enabled for your account. (Use
    DescribeAccountAuditConfiguration to see the list of all checks, including those that are enabled or use
    UpdateAccountAuditConfiguration to select which checks are enabled.)"""

    scheduled_audit_name: Optional[str] = Field(default=UNSET, alias="scheduledAuditName")
    """The name of the scheduled audit."""

    scheduled_audit_arn: Optional[str] = Field(default=UNSET, alias="scheduledAuditArn")
    """The ARN of the scheduled audit."""


class DescribeScheduledAuditResponseDict(TypedDict):
    frequency: NotRequired[FrequencyOrStr]
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekOrStr]
    target_check_names: NotRequired[list[str]]
    scheduled_audit_name: NotRequired[str]
    scheduled_audit_arn: NotRequired[str]
