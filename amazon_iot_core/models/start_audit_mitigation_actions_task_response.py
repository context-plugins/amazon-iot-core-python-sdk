from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartAuditMitigationActionsTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The unique identifier for the audit mitigation task. This matches the taskId that you specified in the
    request."""


class StartAuditMitigationActionsTaskResponseDict(TypedDict):
    task_id: NotRequired[str]
