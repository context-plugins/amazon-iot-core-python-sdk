from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OtaaV10X(SdkBaseModel):
    app_key: Optional[str] = Field(default=UNSET, alias="AppKey")
    """The AppKey value."""

    app_eui: Optional[str] = Field(default=UNSET, alias="AppEui")
    """The AppEUI value. You specify this value when using LoRaWAN versions v1.0.2 or v1.0.3."""

    join_eui: Optional[str] = Field(default=UNSET, alias="JoinEui")
    """The JoinEUI value. You specify this value instead of the AppEUI when using LoRaWAN version v1.0.4."""

    gen_app_key: Optional[str] = Field(default=UNSET, alias="GenAppKey")
    """The GenAppKey value."""


class OtaaV10XDict(TypedDict):
    app_key: NotRequired[str]
    app_eui: NotRequired[str]
    join_eui: NotRequired[str]
    gen_app_key: NotRequired[str]
