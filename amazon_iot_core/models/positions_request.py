from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PositionsRequest(SdkBaseModel):
    position: list[float] = Field(alias="Position")
    """The position information of the resource."""


class PositionsRequestDict(TypedDict):
    position: list[float]
