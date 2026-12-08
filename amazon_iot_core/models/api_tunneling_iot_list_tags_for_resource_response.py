from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_tunneling_iot_tag import ApiTunnelingIotTag, ApiTunnelingIotTagDict


class ApiTunnelingIotListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[ApiTunnelingIotTag]] = UNSET
    """The tags for the specified resource."""


class ApiTunnelingIotListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[ApiTunnelingIotTagDict]]
