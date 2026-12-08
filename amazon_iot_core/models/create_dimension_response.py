from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDimensionResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """A unique identifier for the dimension."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the created dimension."""


class CreateDimensionResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
