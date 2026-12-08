from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mitigation_action_params import MitigationActionParams, MitigationActionParamsDict


class MitigationactionsActionsRequestUpdateMitigationAction(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM role that is used to apply the mitigation action."""

    action_params: Optional[MitigationActionParams] = Field(default=UNSET, alias="actionParams")


class MitigationactionsActionsRequestUpdateMitigationActionDict(TypedDict):
    role_arn: NotRequired[str]
    action_params: NotRequired[MitigationActionParamsDict]
