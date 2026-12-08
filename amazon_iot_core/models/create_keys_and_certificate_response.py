from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_pair import KeyPair, KeyPairDict


class CreateKeysAndCertificateResponse(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The ARN of the certificate."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The ID of the certificate. IoT issues a default subject name for the certificate (for example, IoT
    Certificate)."""

    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    """The certificate data, in PEM format."""

    key_pair: Optional[KeyPair] = Field(default=UNSET, alias="keyPair")


class CreateKeysAndCertificateResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    certificate_pem: NotRequired[str]
    key_pair: NotRequired[KeyPairDict]
