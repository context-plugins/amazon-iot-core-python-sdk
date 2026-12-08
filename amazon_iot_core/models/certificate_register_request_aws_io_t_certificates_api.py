from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_certificate_register_request import StatusCertificateRegisterRequestOrStr


class CertificateRegisterRequestAwsIoTCertificatesApi(SdkBaseModel):
    certificate_pem: str = Field(alias="certificatePem")
    """The certificate data, in PEM format."""

    ca_certificate_pem: Optional[str] = Field(default=UNSET, alias="caCertificatePem")
    """The CA certificate used to sign the device certificate being registered."""

    status: Optional[StatusCertificateRegisterRequestOrStr] = UNSET
    """The status of the register certificate request. Valid values that you can use include ACTIVE, INACTIVE, and
    REVOKED."""


class CertificateRegisterRequestAwsIoTCertificatesApiDict(TypedDict):
    certificate_pem: str
    ca_certificate_pem: NotRequired[str]
    status: NotRequired[StatusCertificateRegisterRequestOrStr]
