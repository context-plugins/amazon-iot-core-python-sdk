from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hash_key_type import HashKeyTypeOrStr
from .enums.range_key_type import RangeKeyTypeOrStr


class DynamoDbAction(SdkBaseModel):
    table_name: str = Field(alias="tableName")
    """The name of the DynamoDB table."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access to the DynamoDB table."""

    operation: Optional[str] = UNSET
    """The type of operation to be performed. This follows the substitution template, so it can be ${operation}, but the
    substitution must result in one of the following: INSERT, UPDATE, or DELETE."""

    hash_key_field: str = Field(alias="hashKeyField")
    """The hash key name."""

    hash_key_value: str = Field(alias="hashKeyValue")
    """The hash key value."""

    hash_key_type: Optional[HashKeyTypeOrStr] = Field(default=UNSET, alias="hashKeyType")
    """The hash key type. Valid values are "STRING" or "NUMBER"
    """

    range_key_field: Optional[str] = Field(default=UNSET, alias="rangeKeyField")
    """The range key name."""

    range_key_value: Optional[str] = Field(default=UNSET, alias="rangeKeyValue")
    """The range key value."""

    range_key_type: Optional[RangeKeyTypeOrStr] = Field(default=UNSET, alias="rangeKeyType")
    """The range key type. Valid values are "STRING" or "NUMBER"
    """

    payload_field: Optional[str] = Field(default=UNSET, alias="payloadField")
    """The action payload. This name can be customized."""


class DynamoDbActionDict(TypedDict):
    table_name: str
    role_arn: str
    operation: NotRequired[str]
    hash_key_field: str
    hash_key_value: str
    hash_key_type: NotRequired[HashKeyTypeOrStr]
    range_key_field: NotRequired[str]
    range_key_value: NotRequired[str]
    range_key_type: NotRequired[RangeKeyTypeOrStr]
    payload_field: NotRequired[str]
