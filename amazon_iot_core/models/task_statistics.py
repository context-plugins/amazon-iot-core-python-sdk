from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskStatistics(SdkBaseModel):
    total_checks: Optional[int] = Field(default=UNSET, alias="totalChecks")
    """The number of checks in this audit."""

    in_progress_checks: Optional[int] = Field(default=UNSET, alias="inProgressChecks")
    """The number of checks in progress."""

    waiting_for_data_collection_checks: Optional[int] = Field(default=UNSET, alias="waitingForDataCollectionChecks")
    """The number of checks waiting for data collection."""

    compliant_checks: Optional[int] = Field(default=UNSET, alias="compliantChecks")
    """The number of checks that found compliant resources."""

    non_compliant_checks: Optional[int] = Field(default=UNSET, alias="nonCompliantChecks")
    """The number of checks that found noncompliant resources."""

    failed_checks: Optional[int] = Field(default=UNSET, alias="failedChecks")
    """The number of checks."""

    canceled_checks: Optional[int] = Field(default=UNSET, alias="canceledChecks")
    """The number of checks that did not run because the audit was canceled."""


class TaskStatisticsDict(TypedDict):
    total_checks: NotRequired[int]
    in_progress_checks: NotRequired[int]
    waiting_for_data_collection_checks: NotRequired[int]
    compliant_checks: NotRequired[int]
    non_compliant_checks: NotRequired[int]
    failed_checks: NotRequired[int]
    canceled_checks: NotRequired[int]
