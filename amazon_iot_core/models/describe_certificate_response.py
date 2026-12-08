from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_description import CertificateDescription, CertificateDescriptionDict


class DescribeCertificateResponse(SdkBaseModel):
    certificate_description: Optional[CertificateDescription] = Field(default=UNSET, alias="certificateDescription")


class DescribeCertificateResponseDict(TypedDict):
    certificate_description: NotRequired[CertificateDescriptionDict]
