from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateAbpV11(SdkBaseModel):
    f_cnt_start: Optional[int] = Field(default=UNSET, alias="FCntStart")
    """The FCnt init value."""


class UpdateAbpV11Dict(TypedDict):
    f_cnt_start: NotRequired[int]
