from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartDetectMitigationActionsTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The unique identifier of the task."""


class StartDetectMitigationActionsTaskResponseDict(TypedDict):
    task_id: NotRequired[str]
