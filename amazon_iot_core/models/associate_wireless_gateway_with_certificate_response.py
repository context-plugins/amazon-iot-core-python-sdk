from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateWirelessGatewayWithCertificateResponse(SdkBaseModel):
    iot_certificate_id: Optional[str] = Field(default=UNSET, alias="IotCertificateId")
    """The ID of the certificate associated with the wireless gateway."""


class AssociateWirelessGatewayWithCertificateResponseDict(TypedDict):
    iot_certificate_id: NotRequired[str]
