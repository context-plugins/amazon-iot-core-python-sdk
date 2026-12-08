from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.check_run_status import CheckRunStatusOrStr


class AuditCheckDetails(SdkBaseModel):
    check_run_status: Optional[CheckRunStatusOrStr] = Field(default=UNSET, alias="checkRunStatus")
    """The completion status of this check. One of "IN_PROGRESS", "WAITING_FOR_DATA_COLLECTION", "CANCELED",
    "COMPLETED_COMPLIANT", "COMPLETED_NON_COMPLIANT", or "FAILED"."""

    check_compliant: Optional[bool] = Field(default=UNSET, alias="checkCompliant")
    """True if the check is complete and found all resources compliant."""

    total_resources_count: Optional[int] = Field(default=UNSET, alias="totalResourcesCount")
    """The number of resources on which the check was performed."""

    non_compliant_resources_count: Optional[int] = Field(default=UNSET, alias="nonCompliantResourcesCount")
    """The number of resources that were found noncompliant during the check."""

    suppressed_non_compliant_resources_count: Optional[int] = Field(
        default=UNSET, alias="suppressedNonCompliantResourcesCount"
    )
    """Describes how many of the non-compliant resources created during the evaluation of an audit check were marked as
    suppressed."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The code of any error encountered when this check is performed during this audit. One of
    "INSUFFICIENT_PERMISSIONS" or "AUDIT_CHECK_DISABLED"."""

    message: Optional[str] = UNSET
    """The message associated with any error encountered when this check is performed during this audit."""


class AuditCheckDetailsDict(TypedDict):
    check_run_status: NotRequired[CheckRunStatusOrStr]
    check_compliant: NotRequired[bool]
    total_resources_count: NotRequired[int]
    non_compliant_resources_count: NotRequired[int]
    suppressed_non_compliant_resources_count: NotRequired[int]
    error_code: NotRequired[str]
    message: NotRequired[str]
