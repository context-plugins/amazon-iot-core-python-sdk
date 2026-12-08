from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .propagating_attribute import PropagatingAttribute, PropagatingAttributeDict


class Mqtt5Configuration(SdkBaseModel):
    propagating_attributes: Optional[list[PropagatingAttribute]] = Field(default=UNSET, alias="propagatingAttributes")
    """An object that represents the propagating thing attributes and the connection attributes."""


class Mqtt5ConfigurationDict(TypedDict):
    propagating_attributes: NotRequired[list[PropagatingAttributeDict]]
