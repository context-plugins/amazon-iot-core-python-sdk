from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SqsAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access."""

    queue_url: str = Field(alias="queueUrl")
    """The URL of the Amazon SQS queue."""

    use_base64: Optional[bool] = Field(default=UNSET, alias="useBase64")
    """Specifies whether to use Base64 encoding."""


class SqsActionDict(TypedDict):
    role_arn: str
    queue_url: str
    use_base64: NotRequired[bool]
