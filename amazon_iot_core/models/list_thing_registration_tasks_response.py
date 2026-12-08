from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThingRegistrationTasksResponse(SdkBaseModel):
    task_ids: Optional[list[str]] = Field(default=UNSET, alias="taskIds")
    """A list of bulk thing provisioning task IDs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListThingRegistrationTasksResponseDict(TypedDict):
    task_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
