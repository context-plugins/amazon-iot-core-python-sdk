from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expression_type import ExpressionTypeOrStr


class DestinationsRequestUpdateDestination(SdkBaseModel):
    expression_type: Optional[ExpressionTypeOrStr] = Field(default=UNSET, alias="ExpressionType")
    """The type of value in Expression."""

    expression: Optional[str] = Field(default=UNSET, alias="Expression")
    """The new rule name or topic rule to send messages to."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description of the resource."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the IAM Role that authorizes the destination."""


class DestinationsRequestUpdateDestinationDict(TypedDict):
    expression_type: NotRequired[ExpressionTypeOrStr]
    expression: NotRequired[str]
    description: NotRequired[str]
    role_arn: NotRequired[str]
