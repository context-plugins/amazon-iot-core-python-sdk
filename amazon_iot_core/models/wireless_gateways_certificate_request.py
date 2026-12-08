from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WirelessGatewaysCertificateRequest(SdkBaseModel):
    iot_certificate_id: str = Field(alias="IotCertificateId")
    """The ID of the certificate to associate with the wireless gateway."""


class WirelessGatewaysCertificateRequestDict(TypedDict):
    iot_certificate_id: str
