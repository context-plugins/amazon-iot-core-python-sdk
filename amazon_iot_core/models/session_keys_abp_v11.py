from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionKeysAbpV11(SdkBaseModel):
    f_nwk_s_int_key: Optional[str] = Field(default=UNSET, alias="FNwkSIntKey")
    """The FNwkSIntKey value."""

    s_nwk_s_int_key: Optional[str] = Field(default=UNSET, alias="SNwkSIntKey")
    """The SNwkSIntKey value."""

    nwk_s_enc_key: Optional[str] = Field(default=UNSET, alias="NwkSEncKey")
    """The NwkSEncKey value."""

    app_s_key: Optional[str] = Field(default=UNSET, alias="AppSKey")
    """The AppSKey value."""


class SessionKeysAbpV11Dict(TypedDict):
    f_nwk_s_int_key: NotRequired[str]
    s_nwk_s_int_key: NotRequired[str]
    nwk_s_enc_key: NotRequired[str]
    app_s_key: NotRequired[str]
