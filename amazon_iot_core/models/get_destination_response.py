from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expression_type import ExpressionTypeOrStr


class GetDestinationResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    expression: Optional[str] = Field(default=UNSET, alias="Expression")
    """The rule name or topic rule to send messages to."""

    expression_type: Optional[ExpressionTypeOrStr] = Field(default=UNSET, alias="ExpressionType")
    """The type of value in Expression."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the resource."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the IAM Role that authorizes the destination."""


class GetDestinationResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    expression: NotRequired[str]
    expression_type: NotRequired[ExpressionTypeOrStr]
    description: NotRequired[str]
    role_arn: NotRequired[str]
