from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskStatisticsForAuditCheck(SdkBaseModel):
    total_findings_count: Optional[int] = Field(default=UNSET, alias="totalFindingsCount")
    """The total number of findings to which a task is being applied."""

    failed_findings_count: Optional[int] = Field(default=UNSET, alias="failedFindingsCount")
    """The number of findings for which at least one of the actions failed when applied."""

    succeeded_findings_count: Optional[int] = Field(default=UNSET, alias="succeededFindingsCount")
    """The number of findings for which all mitigation actions succeeded when applied."""

    skipped_findings_count: Optional[int] = Field(default=UNSET, alias="skippedFindingsCount")
    """The number of findings skipped because of filter conditions provided in the parameters to the command."""

    canceled_findings_count: Optional[int] = Field(default=UNSET, alias="canceledFindingsCount")
    """The number of findings to which the mitigation action task was canceled when applied."""


class TaskStatisticsForAuditCheckDict(TypedDict):
    total_findings_count: NotRequired[int]
    failed_findings_count: NotRequired[int]
    succeeded_findings_count: NotRequired[int]
    skipped_findings_count: NotRequired[int]
    canceled_findings_count: NotRequired[int]
