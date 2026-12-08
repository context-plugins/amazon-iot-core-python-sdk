from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access to the Amazon Kinesis stream."""

    stream_name: str = Field(alias="streamName")
    """The name of the Amazon Kinesis stream."""

    partition_key: Optional[str] = Field(default=UNSET, alias="partitionKey")
    """The partition key."""


class KinesisActionDict(TypedDict):
    role_arn: str
    stream_name: str
    partition_key: NotRequired[str]
