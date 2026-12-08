from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestWirelessDeviceResponse(SdkBaseModel):
    result: Optional[str] = Field(default=UNSET, alias="Result")
    """The result returned by the test."""


class TestWirelessDeviceResponseDict(TypedDict):
    result: NotRequired[str]
