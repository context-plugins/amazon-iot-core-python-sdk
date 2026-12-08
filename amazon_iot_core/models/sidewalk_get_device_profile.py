from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dak_certificate_metadata import DakCertificateMetadata, DakCertificateMetadataDict


class SidewalkGetDeviceProfile(SdkBaseModel):
    application_server_public_key: Optional[str] = Field(default=UNSET, alias="ApplicationServerPublicKey")
    """The Sidewalk application server public key."""

    qualification_status: Optional[bool] = Field(default=UNSET, alias="QualificationStatus")
    """Gets information about the certification status of a Sidewalk device profile."""

    dak_certificate_metadata: Optional[list[DakCertificateMetadata]] = Field(
        default=UNSET, alias="DakCertificateMetadata"
    )
    """The DAK certificate information of the Sidewalk device profile."""


class SidewalkGetDeviceProfileDict(TypedDict):
    application_server_public_key: NotRequired[str]
    qualification_status: NotRequired[bool]
    dak_certificate_metadata: NotRequired[list[DakCertificateMetadataDict]]
