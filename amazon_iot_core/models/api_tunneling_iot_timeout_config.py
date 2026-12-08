from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiTunnelingIotTimeoutConfig(SdkBaseModel):
    max_lifetime_timeout_minutes: Optional[int] = Field(default=UNSET, alias="maxLifetimeTimeoutMinutes")
    """The maximum amount of time (in minutes) a tunnel can remain open. If not specified, maxLifetimeTimeoutMinutes
    defaults to 720 minutes. Valid values are from 1 minute to 12 hours (720 minutes)"""


class ApiTunnelingIotTimeoutConfigDict(TypedDict):
    max_lifetime_timeout_minutes: NotRequired[int]
