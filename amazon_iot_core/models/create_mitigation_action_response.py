from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateMitigationActionResponse(SdkBaseModel):
    action_arn: Optional[str] = Field(default=UNSET, alias="actionArn")
    """The ARN for the new mitigation action."""

    action_id: Optional[str] = Field(default=UNSET, alias="actionId")
    """A unique identifier for the new mitigation action."""


class CreateMitigationActionResponseDict(TypedDict):
    action_arn: NotRequired[str]
    action_id: NotRequired[str]
