from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mitigation_action_params import MitigationActionParams, MitigationActionParamsDict


class MitigationAction(SdkBaseModel):
    name: Optional[str] = UNSET
    """A user-friendly name for the mitigation action."""

    id: Optional[str] = UNSET
    """A unique identifier for the mitigation action."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role ARN used to apply this mitigation action."""

    action_params: Optional[MitigationActionParams] = Field(default=UNSET, alias="actionParams")


class MitigationActionDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    role_arn: NotRequired[str]
    action_params: NotRequired[MitigationActionParamsDict]
