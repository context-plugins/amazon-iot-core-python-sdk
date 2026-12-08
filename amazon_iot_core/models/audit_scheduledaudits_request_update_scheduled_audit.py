from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_of_week_audit_scheduledaudits_request_update_scheduled_audit import (
    DayOfWeekAuditScheduledauditsRequestUpdateScheduledAuditOrStr,
)
from .enums.frequency_audit_scheduledaudits_request_update_scheduled_audit import (
    FrequencyAuditScheduledauditsRequestUpdateScheduledAuditOrStr,
)


class AuditScheduledauditsRequestUpdateScheduledAudit(SdkBaseModel):
    frequency: Optional[FrequencyAuditScheduledauditsRequestUpdateScheduledAuditOrStr] = UNSET
    """How often the scheduled audit takes place, either DAILY, WEEKLY, BIWEEKLY, or MONTHLY. The start time of each
    audit is determined by the system."""

    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    """The day of the month on which the scheduled audit takes place. This can be 1 through 31 or LAST. This field is
    required if the frequency parameter is set to MONTHLY. If days 29-31 are specified, and the month does not have that
    many days, the audit takes place on the "LAST" day of the month."""

    day_of_week: Optional[DayOfWeekAuditScheduledauditsRequestUpdateScheduledAuditOrStr] = Field(
        default=UNSET, alias="dayOfWeek"
    )
    """The day of the week on which the scheduled audit takes place. This can be one of SUN, MON, TUE, WED, THU, FRI, or
    SAT. This field is required if the "frequency" parameter is set to WEEKLY or BIWEEKLY."""

    target_check_names: Optional[list[str]] = Field(default=UNSET, alias="targetCheckNames")
    """Which checks are performed during the scheduled audit. Checks must be enabled for your account. (Use
    DescribeAccountAuditConfiguration to see the list of all checks, including those that are enabled or use
    UpdateAccountAuditConfiguration to select which checks are enabled.)"""


class AuditScheduledauditsRequestUpdateScheduledAuditDict(TypedDict):
    frequency: NotRequired[FrequencyAuditScheduledauditsRequestUpdateScheduledAuditOrStr]
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekAuditScheduledauditsRequestUpdateScheduledAuditOrStr]
    target_check_names: NotRequired[list[str]]
