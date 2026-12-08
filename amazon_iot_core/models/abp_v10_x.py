from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_keys_abp_v10_x import SessionKeysAbpV10X, SessionKeysAbpV10XDict


class AbpV10X(SdkBaseModel):
    dev_addr: Optional[str] = Field(default=UNSET, alias="DevAddr")
    """The DevAddr value."""

    session_keys: Optional[SessionKeysAbpV10X] = Field(default=UNSET, alias="SessionKeys")
    f_cnt_start: Optional[int] = Field(default=UNSET, alias="FCntStart")
    """The FCnt init value."""


class AbpV10XDict(TypedDict):
    dev_addr: NotRequired[str]
    session_keys: NotRequired[SessionKeysAbpV10XDict]
    f_cnt_start: NotRequired[int]
