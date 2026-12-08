from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_of_week_scheduled_audit_metadata import DayOfWeekScheduledAuditMetadataOrStr
from .enums.frequency_scheduled_audit_metadata import FrequencyScheduledAuditMetadataOrStr


class ScheduledAuditMetadata(SdkBaseModel):
    scheduled_audit_name: Optional[str] = Field(default=UNSET, alias="scheduledAuditName")
    """The name of the scheduled audit."""

    scheduled_audit_arn: Optional[str] = Field(default=UNSET, alias="scheduledAuditArn")
    """The ARN of the scheduled audit."""

    frequency: Optional[FrequencyScheduledAuditMetadataOrStr] = UNSET
    """How often the scheduled audit occurs."""

    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    """The day of the month on which the scheduled audit is run (if the frequency is "MONTHLY"). If days 29-31 are
    specified, and the month does not have that many days, the audit takes place on the "LAST" day of the month."""

    day_of_week: Optional[DayOfWeekScheduledAuditMetadataOrStr] = Field(default=UNSET, alias="dayOfWeek")
    """The day of the week on which the scheduled audit is run (if the frequency is "WEEKLY" or "BIWEEKLY")."""


class ScheduledAuditMetadataDict(TypedDict):
    scheduled_audit_name: NotRequired[str]
    scheduled_audit_arn: NotRequired[str]
    frequency: NotRequired[FrequencyScheduledAuditMetadataOrStr]
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekScheduledAuditMetadataOrStr]
