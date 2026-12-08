from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_certificate_register_no_ca_request import StatusCertificateRegisterNoCaRequestOrStr


class CertificateRegisterNoCaRequest(SdkBaseModel):
    certificate_pem: str = Field(alias="certificatePem")
    """The certificate data, in PEM format."""

    status: Optional[StatusCertificateRegisterNoCaRequestOrStr] = UNSET
    """The status of the register certificate request."""


class CertificateRegisterNoCaRequestDict(TypedDict):
    certificate_pem: str
    status: NotRequired[StatusCertificateRegisterNoCaRequestOrStr]
