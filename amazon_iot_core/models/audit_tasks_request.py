from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AuditTasksRequest(SdkBaseModel):
    target_check_names: list[str] = Field(alias="targetCheckNames")
    """Which checks are performed during the audit. The checks you specify must be enabled for your account or an
    exception occurs. Use DescribeAccountAuditConfiguration to see the list of all checks, including those that are
    enabled or UpdateAccountAuditConfiguration to select which checks are enabled."""


class AuditTasksRequestDict(TypedDict):
    target_check_names: list[str]
