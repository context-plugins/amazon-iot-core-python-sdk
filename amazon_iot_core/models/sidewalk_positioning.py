from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SidewalkPositioning(SdkBaseModel):
    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The location destination name of the Sidewalk device."""


class SidewalkPositioningDict(TypedDict):
    destination_name: NotRequired[str]
