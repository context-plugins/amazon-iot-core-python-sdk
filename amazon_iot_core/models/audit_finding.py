from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.severity import SeverityOrStr
from .non_compliant_resource import NonCompliantResource, NonCompliantResourceDict
from .related_resource import RelatedResource, RelatedResourceDict


class AuditFinding(SdkBaseModel):
    finding_id: Optional[str] = Field(default=UNSET, alias="findingId")
    """A unique identifier for this set of audit findings. This identifier is used to apply mitigation tasks to one or
    more sets of findings."""

    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The ID of the audit that generated this result (finding)."""

    check_name: Optional[str] = Field(default=UNSET, alias="checkName")
    """The audit check that generated this result."""

    task_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskStartTime")
    """The time the audit started."""

    finding_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="findingTime")
    """The time the result (finding) was discovered."""

    severity: Optional[SeverityOrStr] = UNSET
    """The severity of the result (finding)."""

    non_compliant_resource: Optional[NonCompliantResource] = Field(default=UNSET, alias="nonCompliantResource")
    related_resources: Optional[list[RelatedResource]] = Field(default=UNSET, alias="relatedResources")
    """The list of related resources."""

    reason_for_non_compliance: Optional[str] = Field(default=UNSET, alias="reasonForNonCompliance")
    """The reason the resource was noncompliant."""

    reason_for_non_compliance_code: Optional[str] = Field(default=UNSET, alias="reasonForNonComplianceCode")
    """A code that indicates the reason that the resource was noncompliant."""

    is_suppressed: Optional[bool] = Field(default=UNSET, alias="isSuppressed")
    """Indicates whether the audit finding was suppressed or not during reporting."""


class AuditFindingDict(TypedDict):
    finding_id: NotRequired[str]
    task_id: NotRequired[str]
    check_name: NotRequired[str]
    task_start_time: NotRequired[RFC3339DateTime]
    finding_time: NotRequired[RFC3339DateTime]
    severity: NotRequired[SeverityOrStr]
    non_compliant_resource: NotRequired[NonCompliantResourceDict]
    related_resources: NotRequired[list[RelatedResourceDict]]
    reason_for_non_compliance: NotRequired[str]
    reason_for_non_compliance_code: NotRequired[str]
    is_suppressed: NotRequired[bool]
