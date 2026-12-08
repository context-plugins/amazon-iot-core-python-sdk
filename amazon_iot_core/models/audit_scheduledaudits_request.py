from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_of_week_audit_scheduledaudits_request import DayOfWeekAuditScheduledauditsRequestOrStr
from .enums.frequency_audit_scheduledaudits_request import FrequencyAuditScheduledauditsRequestOrStr
from .tag_model import TagModel, TagModelDict


class AuditScheduledauditsRequest(SdkBaseModel):
    frequency: FrequencyAuditScheduledauditsRequestOrStr
    """How often the scheduled audit takes place, either DAILY, WEEKLY, BIWEEKLY or MONTHLY. The start time of each
    audit is determined by the system."""

    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    """The day of the month on which the scheduled audit takes place. This can be "1" through "31" or "LAST". This field
    is required if the "frequency" parameter is set to MONTHLY. If days 29 to 31 are specified, and the month doesn't
    have that many days, the audit takes place on the LAST day of the month."""

    day_of_week: Optional[DayOfWeekAuditScheduledauditsRequestOrStr] = Field(default=UNSET, alias="dayOfWeek")
    """The day of the week on which the scheduled audit takes place, either SUN, MON, TUE, WED, THU, FRI, or SAT. This
    field is required if the frequency parameter is set to WEEKLY or BIWEEKLY."""

    target_check_names: list[str] = Field(alias="targetCheckNames")
    """Which checks are performed during the scheduled audit. Checks must be enabled for your account. (Use
    DescribeAccountAuditConfiguration to see the list of all checks, including those that are enabled or use
    UpdateAccountAuditConfiguration to select which checks are enabled.)"""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the scheduled audit."""


class AuditScheduledauditsRequestDict(TypedDict):
    frequency: FrequencyAuditScheduledauditsRequestOrStr
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekAuditScheduledauditsRequestOrStr]
    target_check_names: list[str]
    tags: NotRequired[list[TagModelDict]]
