from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_list import CertificateList, CertificateListDict
from .enums.status_aws_io_t_wireless_devices_api import StatusAwsIoTWirelessDevicesApiOrStr
from .sidewalk_positioning import SidewalkPositioning, SidewalkPositioningDict


class SidewalkDevice(SdkBaseModel):
    amazon_id: Optional[str] = Field(default=UNSET, alias="AmazonId")
    sidewalk_id: Optional[str] = Field(default=UNSET, alias="SidewalkId")
    """The sidewalk device identification."""

    sidewalk_manufacturing_sn: Optional[str] = Field(default=UNSET, alias="SidewalkManufacturingSn")
    """The Sidewalk manufacturing series number."""

    device_certificates: Optional[list[CertificateList]] = Field(default=UNSET, alias="DeviceCertificates")
    """The sidewalk device certificates for Ed25519 and P256r1."""

    private_keys: Optional[list[CertificateList]] = Field(default=UNSET, alias="PrivateKeys")
    """The Sidewalk device private keys that will be used for onboarding the device."""

    device_profile_id: Optional[str] = Field(default=UNSET, alias="DeviceProfileId")
    """The ID of the Sidewalk device profile."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="CertificateId")
    """The ID of the Sidewalk device profile."""

    status: Optional[StatusAwsIoTWirelessDevicesApiOrStr] = Field(default=UNSET, alias="Status")
    """The Sidewalk device status, such as provisioned or registered."""

    positioning: Optional[SidewalkPositioning] = Field(default=UNSET, alias="Positioning")


class SidewalkDeviceDict(TypedDict):
    amazon_id: NotRequired[str]
    sidewalk_id: NotRequired[str]
    sidewalk_manufacturing_sn: NotRequired[str]
    device_certificates: NotRequired[list[CertificateListDict]]
    private_keys: NotRequired[list[CertificateListDict]]
    device_profile_id: NotRequired[str]
    certificate_id: NotRequired[str]
    status: NotRequired[StatusAwsIoTWirelessDevicesApiOrStr]
    positioning: NotRequired[SidewalkPositioningDict]
