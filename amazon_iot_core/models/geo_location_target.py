from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order import OrderOrStr


class GeoLocationTarget(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the geolocation target field. If the target field is part of a named shadow, you must select the
    named shadow using the namedShadow filter."""

    order: Optional[OrderOrStr] = UNSET
    """The order of the geolocation target field. This field is optional. The default value is LatLon."""


class GeoLocationTargetDict(TypedDict):
    name: NotRequired[str]
    order: NotRequired[OrderOrStr]
