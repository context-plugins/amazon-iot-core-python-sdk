from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteThingShadowResponse(SdkBaseModel):
    payload: str
    """The state information, in JSON format."""


class DeleteThingShadowResponseDict(TypedDict):
    payload: str
