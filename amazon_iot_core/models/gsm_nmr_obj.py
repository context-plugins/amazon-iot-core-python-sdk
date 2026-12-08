from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_identity import GlobalIdentity, GlobalIdentityDict


class GsmNmrObj(SdkBaseModel):
    bsic: int = Field(alias="Bsic")
    """GSM base station identity code (BSIC)."""

    bcch: int = Field(alias="Bcch")
    """GSM broadcast control channel."""

    rx_level: Optional[int] = Field(default=UNSET, alias="RxLevel")
    """Rx level, which is the received signal power, measured in dBm (decibel-milliwatts)."""

    global_identity: Optional[GlobalIdentity] = Field(default=UNSET, alias="GlobalIdentity")


class GsmNmrObjDict(TypedDict):
    bsic: int
    bcch: int
    rx_level: NotRequired[int]
    global_identity: NotRequired[GlobalIdentityDict]
