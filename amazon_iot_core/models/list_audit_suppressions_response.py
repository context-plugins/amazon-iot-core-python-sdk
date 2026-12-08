from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_suppression import AuditSuppression, AuditSuppressionDict


class ListAuditSuppressionsResponse(SdkBaseModel):
    suppressions: Optional[list[AuditSuppression]] = UNSET
    """List of audit suppressions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListAuditSuppressionsResponseDict(TypedDict):
    suppressions: NotRequired[list[AuditSuppressionDict]]
    next_token: NotRequired[str]
