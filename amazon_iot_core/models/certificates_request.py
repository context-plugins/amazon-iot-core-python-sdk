from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CertificatesRequest(SdkBaseModel):
    certificate_signing_request: str = Field(alias="certificateSigningRequest")
    """The certificate signing request (CSR)."""


class CertificatesRequestDict(TypedDict):
    certificate_signing_request: str
