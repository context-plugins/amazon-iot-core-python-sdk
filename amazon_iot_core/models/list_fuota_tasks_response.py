from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fuota_task import FuotaTask, FuotaTaskDict


class ListFuotaTasksResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """To retrieve the next set of results, the nextToken value from a previous response; otherwise null to receive the
    first set of results."""

    fuota_task_list: Optional[list[FuotaTask]] = Field(default=UNSET, alias="FuotaTaskList")


class ListFuotaTasksResponseDict(TypedDict):
    next_token: NotRequired[str]
    fuota_task_list: NotRequired[list[FuotaTaskDict]]
