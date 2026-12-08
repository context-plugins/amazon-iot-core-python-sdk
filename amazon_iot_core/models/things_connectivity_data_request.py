from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingsConnectivityDataRequest(SdkBaseModel):
    include_socket_information: Optional[bool] = Field(default=UNSET, alias="includeSocketInformation")
    """Specifies if socket information (sourcePort, targetPort, sourceIp, targetIp, vpcEndpointId) should be included in
    the GetThingConnectivityData response. Set to true to include socket information. Set to false to omit socket
    information. By default, this is set to false."""


class ThingsConnectivityDataRequestDict(TypedDict):
    include_socket_information: NotRequired[bool]
