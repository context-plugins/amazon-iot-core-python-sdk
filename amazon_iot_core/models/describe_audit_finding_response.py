from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_finding import AuditFinding, AuditFindingDict


class DescribeAuditFindingResponse(SdkBaseModel):
    finding: Optional[AuditFinding] = UNSET


class DescribeAuditFindingResponseDict(TypedDict):
    finding: NotRequired[AuditFindingDict]
