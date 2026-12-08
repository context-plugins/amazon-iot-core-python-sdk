from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuditMitigationActionsTaskTarget(SdkBaseModel):
    audit_task_id: Optional[str] = Field(default=UNSET, alias="auditTaskId")
    """If the task will apply a mitigation action to findings from a specific audit, this value uniquely identifies the
    audit."""

    finding_ids: Optional[list[str]] = Field(default=UNSET, alias="findingIds")
    """If the task will apply a mitigation action to one or more listed findings, this value uniquely identifies those
    findings."""

    audit_check_to_reason_code_filter: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="auditCheckToReasonCodeFilter"
    )
    """Specifies a filter in the form of an audit check and set of reason codes that identify the findings from the
    audit to which the audit mitigation actions task apply."""


class AuditMitigationActionsTaskTargetDict(TypedDict):
    audit_task_id: NotRequired[str]
    finding_ids: NotRequired[list[str]]
    audit_check_to_reason_code_filter: NotRequired[dict[str, Any]]
