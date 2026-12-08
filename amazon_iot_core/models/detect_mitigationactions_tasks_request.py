from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detect_mitigation_actions_task_target import (
    DetectMitigationActionsTaskTarget,
    DetectMitigationActionsTaskTargetDict,
)
from .violation_event_occurrence_range import ViolationEventOccurrenceRange, ViolationEventOccurrenceRangeDict


class DetectMitigationactionsTasksRequest(SdkBaseModel):
    target: DetectMitigationActionsTaskTarget
    actions: list[str]
    """The actions to be performed when a device has unexpected behavior."""

    violation_event_occurrence_range: Optional[ViolationEventOccurrenceRange] = Field(
        default=UNSET, alias="violationEventOccurrenceRange"
    )
    include_only_active_violations: Optional[bool] = Field(default=UNSET, alias="includeOnlyActiveViolations")
    """Specifies to list only active violations."""

    include_suppressed_alerts: Optional[bool] = Field(default=UNSET, alias="includeSuppressedAlerts")
    """Specifies to include suppressed alerts."""

    client_request_token: str = Field(alias="clientRequestToken")
    """Each mitigation action task must have a unique client request token. If you try to create a new task with the
    same token as a task that already exists, an exception occurs. If you omit this value, Amazon Web Services SDKs will
    automatically generate a unique client request."""


class DetectMitigationactionsTasksRequestDict(TypedDict):
    target: DetectMitigationActionsTaskTargetDict
    actions: list[str]
    violation_event_occurrence_range: NotRequired[ViolationEventOccurrenceRangeDict]
    include_only_active_violations: NotRequired[bool]
    include_suppressed_alerts: NotRequired[bool]
    client_request_token: str
