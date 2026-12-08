from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PropagatingAttribute(SdkBaseModel):
    user_property_key: Optional[str] = Field(default=UNSET, alias="userPropertyKey")
    """The key of the user property key-value pair."""

    thing_attribute: Optional[str] = Field(default=UNSET, alias="thingAttribute")
    """The user-defined thing attribute that is propagating for MQTT 5 message enrichment."""

    connection_attribute: Optional[str] = Field(default=UNSET, alias="connectionAttribute")
    """The attribute associated with the connection between a device and Amazon Web Services IoT Core."""


class PropagatingAttributeDict(TypedDict):
    user_property_key: NotRequired[str]
    thing_attribute: NotRequired[str]
    connection_attribute: NotRequired[str]
