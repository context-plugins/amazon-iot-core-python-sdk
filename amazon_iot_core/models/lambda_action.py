from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaAction(SdkBaseModel):
    function_arn: str = Field(alias="functionArn")
    """The ARN of the Lambda function."""


class LambdaActionDict(TypedDict):
    function_arn: str
