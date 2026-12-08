from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_mitigation_actions_task_metadata import (
    AuditMitigationActionsTaskMetadata,
    AuditMitigationActionsTaskMetadataDict,
)


class ListAuditMitigationActionsTasksResponse(SdkBaseModel):
    tasks: Optional[list[AuditMitigationActionsTaskMetadata]] = UNSET
    """The collection of audit mitigation tasks that matched the filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""


class ListAuditMitigationActionsTasksResponseDict(TypedDict):
    tasks: NotRequired[list[AuditMitigationActionsTaskMetadataDict]]
    next_token: NotRequired[str]
