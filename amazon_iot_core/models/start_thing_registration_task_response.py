from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartThingRegistrationTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The bulk thing provisioning task ID."""


class StartThingRegistrationTaskResponseDict(TypedDict):
    task_id: NotRequired[str]
