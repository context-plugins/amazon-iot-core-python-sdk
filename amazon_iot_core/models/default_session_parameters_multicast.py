from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultSessionParametersMulticast(SdkBaseModel):
    dl_dr: Optional[int] = Field(default=UNSET, alias="DlDr")
    dl_freq: Optional[int] = Field(default=UNSET, alias="DlFreq")


class DefaultSessionParametersMulticastDict(TypedDict):
    dl_dr: NotRequired[int]
    dl_freq: NotRequired[int]
