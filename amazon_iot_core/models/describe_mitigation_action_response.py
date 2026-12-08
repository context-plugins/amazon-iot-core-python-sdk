from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_type import ActionTypeOrStr
from .mitigation_action_params import MitigationActionParams, MitigationActionParamsDict


class DescribeMitigationActionResponse(SdkBaseModel):
    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    """The friendly name that uniquely identifies the mitigation action."""

    action_type: Optional[ActionTypeOrStr] = Field(default=UNSET, alias="actionType")
    """The type of mitigation action."""

    action_arn: Optional[str] = Field(default=UNSET, alias="actionArn")
    """The ARN that identifies this migration action."""

    action_id: Optional[str] = Field(default=UNSET, alias="actionId")
    """A unique identifier for this action."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM role used to apply this action."""

    action_params: Optional[MitigationActionParams] = Field(default=UNSET, alias="actionParams")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date and time when the mitigation action was added to your Amazon Web Services accounts."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time when the mitigation action was last changed."""


class DescribeMitigationActionResponseDict(TypedDict):
    action_name: NotRequired[str]
    action_type: NotRequired[ActionTypeOrStr]
    action_arn: NotRequired[str]
    action_id: NotRequired[str]
    role_arn: NotRequired[str]
    action_params: NotRequired[MitigationActionParamsDict]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
