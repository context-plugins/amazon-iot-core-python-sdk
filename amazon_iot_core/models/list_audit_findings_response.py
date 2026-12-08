from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_finding import AuditFinding, AuditFindingDict


class ListAuditFindingsResponse(SdkBaseModel):
    findings: Optional[list[AuditFinding]] = UNSET
    """The findings (results) of the audit."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListAuditFindingsResponseDict(TypedDict):
    findings: NotRequired[list[AuditFindingDict]]
    next_token: NotRequired[str]
