from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class AuditFindingsRequest(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """A filter to limit results to the audit with the specified ID. You must specify either the taskId or the startTime
    and endTime, but not both."""

    check_name: Optional[str] = Field(default=UNSET, alias="checkName")
    """A filter to limit results to the findings for the specified audit check."""

    resource_identifier: Optional[ResourceIdentifier] = Field(default=UNSET, alias="resourceIdentifier")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return at one time. The default is 25."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """A filter to limit results to those found after the specified time. You must specify either the startTime and
    endTime or the taskId, but not both."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """A filter to limit results to those found before the specified time. You must specify either the startTime and
    endTime or the taskId, but not both."""

    list_suppressed_findings: Optional[bool] = Field(default=UNSET, alias="listSuppressedFindings")
    """Boolean flag indicating whether only the suppressed findings or the unsuppressed findings should be listed. If
    this parameter isn't provided, the response will list both suppressed and unsuppressed findings."""


class AuditFindingsRequestDict(TypedDict):
    task_id: NotRequired[str]
    check_name: NotRequired[str]
    resource_identifier: NotRequired[ResourceIdentifierDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    list_suppressed_findings: NotRequired[bool]
