from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .put_item_input import PutItemInput, PutItemInputDict


class DynamoDBv2Action(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access to the DynamoDB table."""

    put_item: PutItemInput = Field(alias="putItem")


class DynamoDBv2ActionDict(TypedDict):
    role_arn: str
    put_item: PutItemInputDict
