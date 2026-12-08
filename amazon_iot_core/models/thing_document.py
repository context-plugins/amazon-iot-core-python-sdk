from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_connectivity import ThingConnectivity, ThingConnectivityDict


class ThingDocument(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The thing name."""

    thing_id: Optional[str] = Field(default=UNSET, alias="thingId")
    """The thing ID."""

    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    """The thing type name."""

    thing_group_names: Optional[list[str]] = Field(default=UNSET, alias="thingGroupNames")
    """Thing group and billing group names."""

    attributes: Optional[dict[str, str]] = UNSET
    """The attributes."""

    shadow: Optional[str] = UNSET
    """The unnamed shadow and named shadow. For more information about shadows, see IoT Device Shadow service."""

    device_defender: Optional[str] = Field(default=UNSET, alias="deviceDefender")
    """Contains Device Defender data. For more information about Device Defender, see Device Defender."""

    connectivity: Optional[ThingConnectivity] = UNSET


class ThingDocumentDict(TypedDict):
    thing_name: NotRequired[str]
    thing_id: NotRequired[str]
    thing_type_name: NotRequired[str]
    thing_group_names: NotRequired[list[str]]
    attributes: NotRequired[dict[str, str]]
    shadow: NotRequired[str]
    device_defender: NotRequired[str]
    connectivity: NotRequired[ThingConnectivityDict]
