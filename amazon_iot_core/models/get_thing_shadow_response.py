from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetThingShadowResponse(SdkBaseModel):
    payload: Optional[str] = UNSET
    """The state information, in JSON format."""


class GetThingShadowResponseDict(TypedDict):
    payload: NotRequired[str]
