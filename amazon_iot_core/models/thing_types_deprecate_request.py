from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingTypesDeprecateRequest(SdkBaseModel):
    undo_deprecate: Optional[bool] = Field(default=UNSET, alias="undoDeprecate")
    """Whether to undeprecate a deprecated thing type. If true, the thing type will not be deprecated anymore and you
    can associate it with things."""


class ThingTypesDeprecateRequestDict(TypedDict):
    undo_deprecate: NotRequired[bool]
