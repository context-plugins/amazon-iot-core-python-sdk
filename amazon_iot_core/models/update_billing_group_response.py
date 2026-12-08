from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateBillingGroupResponse(SdkBaseModel):
    version: Optional[int] = UNSET
    """The latest version of the billing group."""


class UpdateBillingGroupResponseDict(TypedDict):
    version: NotRequired[int]
