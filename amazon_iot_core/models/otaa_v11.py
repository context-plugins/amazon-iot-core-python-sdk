from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OtaaV11(SdkBaseModel):
    app_key: Optional[str] = Field(default=UNSET, alias="AppKey")
    """The AppKey value."""

    nwk_key: Optional[str] = Field(default=UNSET, alias="NwkKey")
    """The NwkKey value."""

    join_eui: Optional[str] = Field(default=UNSET, alias="JoinEui")
    """The JoinEUI value."""


class OtaaV11Dict(TypedDict):
    app_key: NotRequired[str]
    nwk_key: NotRequired[str]
    join_eui: NotRequired[str]
