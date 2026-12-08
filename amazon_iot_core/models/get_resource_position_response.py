from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePositionResponse(SdkBaseModel):
    geo_json_payload: Optional[str] = Field(default=UNSET, alias="GeoJsonPayload")
    """The position information of the resource, displayed as a JSON payload. The payload uses the GeoJSON format, which
    a format that's used to encode geographic data structures. For more information, see GeoJSON."""


class GetResourcePositionResponseDict(TypedDict):
    geo_json_payload: NotRequired[str]
