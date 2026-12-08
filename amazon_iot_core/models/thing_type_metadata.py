from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ThingTypeMetadata(SdkBaseModel):
    deprecated: Optional[bool] = UNSET
    """Whether the thing type is deprecated. If true, no new things could be associated with this type."""

    deprecation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deprecationDate")
    """The date and time when the thing type was deprecated."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date and time when the thing type was created."""


class ThingTypeMetadataDict(TypedDict):
    deprecated: NotRequired[bool]
    deprecation_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
