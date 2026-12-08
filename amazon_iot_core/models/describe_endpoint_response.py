from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeEndpointResponse(SdkBaseModel):
    endpoint_address: Optional[str] = Field(default=UNSET, alias="endpointAddress")
    """The endpoint. The format of the endpoint is as follows: identifier.iot.region.amazonaws.com."""


class DescribeEndpointResponseDict(TypedDict):
    endpoint_address: NotRequired[str]
