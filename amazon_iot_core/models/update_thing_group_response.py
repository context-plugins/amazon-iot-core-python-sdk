from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateThingGroupResponse(SdkBaseModel):
    version: Optional[int] = UNSET
    """The version of the updated thing group."""


class UpdateThingGroupResponseDict(TypedDict):
    version: NotRequired[int]
