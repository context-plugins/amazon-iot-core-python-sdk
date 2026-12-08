from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_type_aws_io_t_test_authorization_api import ActionTypeAwsIoTTestAuthorizationApiOrStr


class AuthInfo(SdkBaseModel):
    action_type: Optional[ActionTypeAwsIoTTestAuthorizationApiOrStr] = Field(default=UNSET, alias="actionType")
    """The type of action for which the principal is being authorized."""

    resources: list[str]
    """The resources for which the principal is being authorized to perform the specified action."""


class AuthInfoDict(TypedDict):
    action_type: NotRequired[ActionTypeAwsIoTTestAuthorizationApiOrStr]
    resources: list[str]
