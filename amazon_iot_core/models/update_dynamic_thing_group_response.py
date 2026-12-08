from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDynamicThingGroupResponse(SdkBaseModel):
    version: Optional[int] = UNSET
    """The dynamic thing group version."""


class UpdateDynamicThingGroupResponseDict(TypedDict):
    version: NotRequired[int]
