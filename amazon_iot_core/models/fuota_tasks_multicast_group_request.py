from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FuotaTasksMulticastGroupRequest(SdkBaseModel):
    multicast_group_id: str = Field(alias="MulticastGroupId")


class FuotaTasksMulticastGroupRequestDict(TypedDict):
    multicast_group_id: str
