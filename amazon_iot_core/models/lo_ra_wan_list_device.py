from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanListDevice(SdkBaseModel):
    dev_eui: Optional[str] = Field(default=UNSET, alias="DevEui")
    """The DevEUI value."""


class LoRaWanListDeviceDict(TypedDict):
    dev_eui: NotRequired[str]
