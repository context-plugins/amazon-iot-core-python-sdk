from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetWirelessGatewayCertificateResponse(SdkBaseModel):
    iot_certificate_id: Optional[str] = Field(default=UNSET, alias="IotCertificateId")
    """The ID of the certificate associated with the wireless gateway."""

    lo_ra_wan_network_server_certificate_id: Optional[str] = Field(
        default=UNSET, alias="LoRaWANNetworkServerCertificateId"
    )
    """The ID of the certificate that is associated with the wireless gateway and used for the LoRaWANNetworkServer
    endpoint."""


class GetWirelessGatewayCertificateResponseDict(TypedDict):
    iot_certificate_id: NotRequired[str]
    lo_ra_wan_network_server_certificate_id: NotRequired[str]
