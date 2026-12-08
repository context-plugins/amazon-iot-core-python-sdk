from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_format import MessageFormatOrStr


class SnsAction(SdkBaseModel):
    target_arn: str = Field(alias="targetArn")
    """The ARN of the SNS topic."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access."""

    message_format: Optional[MessageFormatOrStr] = Field(default=UNSET, alias="messageFormat")
    """(Optional) The message format of the message to publish. Accepted values are "JSON" and "RAW". The default value
    of the attribute is "RAW". SNS uses this setting to determine if the payload should be parsed and relevant
    platform-specific bits of the payload should be extracted. To read more about SNS message formats, see
    https://docs.aws.amazon.com/sns/latest/dg/json-formats.html refer to their official documentation."""


class SnsActionDict(TypedDict):
    target_arn: str
    role_arn: str
    message_format: NotRequired[MessageFormatOrStr]
