from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_keys_abp_v11 import SessionKeysAbpV11, SessionKeysAbpV11Dict


class AbpV11(SdkBaseModel):
    dev_addr: Optional[str] = Field(default=UNSET, alias="DevAddr")
    """The DevAddr value."""

    session_keys: Optional[SessionKeysAbpV11] = Field(default=UNSET, alias="SessionKeys")
    f_cnt_start: Optional[int] = Field(default=UNSET, alias="FCntStart")
    """The FCnt init value."""


class AbpV11Dict(TypedDict):
    dev_addr: NotRequired[str]
    session_keys: NotRequired[SessionKeysAbpV11Dict]
    f_cnt_start: NotRequired[int]
