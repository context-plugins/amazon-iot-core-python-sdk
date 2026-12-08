from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPositionEstimateResponse(SdkBaseModel):
    geo_json_payload: Optional[str] = Field(default=UNSET, alias="GeoJsonPayload")
    """The position information of the resource, displayed as a JSON payload. The payload is of type blob and uses the
    GeoJSON format, which a format that's used to encode geographic data structures. A sample payload contains the
    timestamp information, the WGS84 coordinates of the location, and the accuracy and confidence level. For more
    information and examples, see Resolve device location (console)."""


class GetPositionEstimateResponseDict(TypedDict):
    geo_json_payload: NotRequired[str]
