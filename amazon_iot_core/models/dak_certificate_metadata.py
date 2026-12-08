from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DakCertificateMetadata(SdkBaseModel):
    certificate_id: str = Field(alias="CertificateId")
    """The certificate ID for the DAK."""

    max_allowed_signature: Optional[int] = Field(default=UNSET, alias="MaxAllowedSignature")
    """The maximum number of signatures that the DAK can sign. A value of -1 indicates that there's no device limit."""

    factory_support: Optional[bool] = Field(default=UNSET, alias="FactorySupport")
    """Whether factory support has been enabled."""

    ap_id: Optional[str] = Field(default=UNSET, alias="ApId")
    """The advertised product ID (APID) that's used for pre-production and production applications."""

    device_type_id: Optional[str] = Field(default=UNSET, alias="DeviceTypeId")
    """The device type ID that's used for prototyping applications."""


class DakCertificateMetadataDict(TypedDict):
    certificate_id: str
    max_allowed_signature: NotRequired[int]
    factory_support: NotRequired[bool]
    ap_id: NotRequired[str]
    device_type_id: NotRequired[str]
