from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_list import CertificateList, CertificateListDict
from .enums.status_sidewalk_list_device import StatusSidewalkListDeviceOrStr
from .sidewalk_positioning import SidewalkPositioning, SidewalkPositioningDict


class SidewalkListDevice(SdkBaseModel):
    amazon_id: Optional[str] = Field(default=UNSET, alias="AmazonId")
    """The Sidewalk Amazon ID."""

    sidewalk_id: Optional[str] = Field(default=UNSET, alias="SidewalkId")
    """The sidewalk device identification."""

    sidewalk_manufacturing_sn: Optional[str] = Field(default=UNSET, alias="SidewalkManufacturingSn")
    """The Sidewalk manufacturing series number."""

    device_certificates: Optional[list[CertificateList]] = Field(default=UNSET, alias="DeviceCertificates")
    """The sidewalk device certificates for Ed25519 and P256r1."""

    device_profile_id: Optional[str] = Field(default=UNSET, alias="DeviceProfileId")
    """Sidewalk object used by list functions."""

    status: Optional[StatusSidewalkListDeviceOrStr] = Field(default=UNSET, alias="Status")
    """The status of the Sidewalk devices, such as provisioned or registered."""

    positioning: Optional[SidewalkPositioning] = Field(default=UNSET, alias="Positioning")


class SidewalkListDeviceDict(TypedDict):
    amazon_id: NotRequired[str]
    sidewalk_id: NotRequired[str]
    sidewalk_manufacturing_sn: NotRequired[str]
    device_certificates: NotRequired[list[CertificateListDict]]
    device_profile_id: NotRequired[str]
    status: NotRequired[StatusSidewalkListDeviceOrStr]
    positioning: NotRequired[SidewalkPositioningDict]
