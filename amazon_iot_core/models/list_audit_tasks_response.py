from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_task_metadata import AuditTaskMetadata, AuditTaskMetadataDict


class ListAuditTasksResponse(SdkBaseModel):
    tasks: Optional[list[AuditTaskMetadata]] = UNSET
    """The audits that were performed during the specified time period."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListAuditTasksResponseDict(TypedDict):
    tasks: NotRequired[list[AuditTaskMetadataDict]]
    next_token: NotRequired[str]
