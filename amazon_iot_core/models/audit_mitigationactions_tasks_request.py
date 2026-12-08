from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .audit_mitigation_actions_task_target import AuditMitigationActionsTaskTarget, AuditMitigationActionsTaskTargetDict


class AuditMitigationactionsTasksRequest(SdkBaseModel):
    target: AuditMitigationActionsTaskTarget
    audit_check_to_actions_mapping: dict[str, Any] = Field(alias="auditCheckToActionsMapping")
    """For an audit check, specifies which mitigation actions to apply. Those actions must be defined in your Amazon Web
    Services accounts."""

    client_request_token: str = Field(alias="clientRequestToken")
    """Each audit mitigation task must have a unique client request token. If you try to start a new task with the same
    token as a task that already exists, an exception occurs. If you omit this value, a unique client request token is
    generated automatically."""


class AuditMitigationactionsTasksRequestDict(TypedDict):
    target: AuditMitigationActionsTaskTargetDict
    audit_check_to_actions_mapping: dict[str, Any]
    client_request_token: str
