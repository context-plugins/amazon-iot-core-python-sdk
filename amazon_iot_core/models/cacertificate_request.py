from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registration_config import RegistrationConfig, RegistrationConfigDict


class CacertificateRequest(SdkBaseModel):
    registration_config: Optional[RegistrationConfig] = Field(default=UNSET, alias="registrationConfig")
    remove_auto_registration: Optional[bool] = Field(default=UNSET, alias="removeAutoRegistration")
    """If true, removes auto registration."""


class CacertificateRequestDict(TypedDict):
    registration_config: NotRequired[RegistrationConfigDict]
    remove_auto_registration: NotRequired[bool]
