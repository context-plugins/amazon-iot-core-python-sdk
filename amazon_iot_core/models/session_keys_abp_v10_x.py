from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionKeysAbpV10X(SdkBaseModel):
    nwk_s_key: Optional[str] = Field(default=UNSET, alias="NwkSKey")
    """The NwkSKey value."""

    app_s_key: Optional[str] = Field(default=UNSET, alias="AppSKey")
    """The AppSKey value."""


class SessionKeysAbpV10XDict(TypedDict):
    nwk_s_key: NotRequired[str]
    app_s_key: NotRequired[str]
