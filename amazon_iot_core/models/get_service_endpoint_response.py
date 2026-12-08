from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_type_aws_io_t_operations_api import ServiceTypeAwsIoTOperationsApiOrStr


class GetServiceEndpointResponse(SdkBaseModel):
    service_type: Optional[ServiceTypeAwsIoTOperationsApiOrStr] = Field(default=UNSET, alias="ServiceType")
    """The endpoint's service type."""

    service_endpoint: Optional[str] = Field(default=UNSET, alias="ServiceEndpoint")
    """The service endpoint value."""

    server_trust: Optional[str] = Field(default=UNSET, alias="ServerTrust")
    """The Root CA of the server trust certificate."""


class GetServiceEndpointResponseDict(TypedDict):
    service_type: NotRequired[ServiceTypeAwsIoTOperationsApiOrStr]
    service_endpoint: NotRequired[str]
    server_trust: NotRequired[str]
