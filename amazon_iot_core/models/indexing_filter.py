from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connectivity_filter import ConnectivityFilter, ConnectivityFilterDict
from .geo_location_target import GeoLocationTarget, GeoLocationTargetDict


class IndexingFilter(SdkBaseModel):
    named_shadow_names: Optional[list[str]] = Field(default=UNSET, alias="namedShadowNames")
    """The shadow names that you select to index. The default maximum number of shadow names for indexing is 10. To
    increase the limit, see Amazon Web Services IoT Device Management Quotas in the Amazon Web Services General
    Reference."""

    geo_locations: Optional[list[GeoLocationTarget]] = Field(default=UNSET, alias="geoLocations")
    """The list of geolocation targets that you select to index. The default maximum number of geolocation targets for
    indexing is 1. To increase the limit, see Amazon Web Services IoT Device Management Quotas in the Amazon Web
    Services General Reference."""

    connectivity: Optional[ConnectivityFilter] = UNSET


class IndexingFilterDict(TypedDict):
    named_shadow_names: NotRequired[list[str]]
    geo_locations: NotRequired[list[GeoLocationTargetDict]]
    connectivity: NotRequired[ConnectivityFilterDict]
