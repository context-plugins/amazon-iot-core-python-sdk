from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCertificateFromCsrResponse(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The Amazon Resource Name (ARN) of the certificate. You can use the ARN as a principal for policy operations."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The ID of the certificate. Certificate management operations only take a certificateId."""

    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    """The certificate data, in PEM format."""


class CreateCertificateFromCsrResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    certificate_pem: NotRequired[str]
