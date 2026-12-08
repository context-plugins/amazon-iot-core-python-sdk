from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MitigationActionIdentifier(SdkBaseModel):
    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    """The friendly name of the mitigation action."""

    action_arn: Optional[str] = Field(default=UNSET, alias="actionArn")
    """The IAM role ARN used to apply this mitigation action."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when this mitigation action was created."""


class MitigationActionIdentifierDict(TypedDict):
    action_name: NotRequired[str]
    action_arn: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
