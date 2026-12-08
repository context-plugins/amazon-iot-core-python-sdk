from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientCertificateConfig(SdkBaseModel):
    client_certificate_callback_arn: Optional[str] = Field(default=UNSET, alias="clientCertificateCallbackArn")
    """The ARN of the Lambda function that IoT invokes after mutual TLS authentication during the connection."""


class ClientCertificateConfigDict(TypedDict):
    client_certificate_callback_arn: NotRequired[str]
