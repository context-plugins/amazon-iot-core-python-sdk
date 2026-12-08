from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransferCertificateResponse(SdkBaseModel):
    transferred_certificate_arn: Optional[str] = Field(default=UNSET, alias="transferredCertificateArn")
    """The ARN of the certificate."""


class TransferCertificateResponseDict(TypedDict):
    transferred_certificate_arn: NotRequired[str]
