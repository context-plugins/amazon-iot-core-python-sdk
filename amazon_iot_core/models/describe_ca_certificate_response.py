from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ca_certificate_description import CaCertificateDescription, CaCertificateDescriptionDict
from .registration_config import RegistrationConfig, RegistrationConfigDict


class DescribeCaCertificateResponse(SdkBaseModel):
    certificate_description: Optional[CaCertificateDescription] = Field(default=UNSET, alias="certificateDescription")
    registration_config: Optional[RegistrationConfig] = Field(default=UNSET, alias="registrationConfig")


class DescribeCaCertificateResponseDict(TypedDict):
    certificate_description: NotRequired[CaCertificateDescriptionDict]
    registration_config: NotRequired[RegistrationConfigDict]
