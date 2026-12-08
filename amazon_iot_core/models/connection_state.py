from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_operations_api import StatusAwsIoTOperationsApiOrStr


class ConnectionState(SdkBaseModel):
    status: Optional[StatusAwsIoTOperationsApiOrStr] = UNSET
    """The connection status of the tunnel. Valid values are CONNECTED and DISCONNECTED."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The last time the connection status was updated."""


class ConnectionStateDict(TypedDict):
    status: NotRequired[StatusAwsIoTOperationsApiOrStr]
    last_updated_at: NotRequired[RFC3339DateTime]
