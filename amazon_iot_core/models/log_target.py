from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_type import TargetTypeOrStr


class LogTarget(SdkBaseModel):
    target_type: TargetTypeOrStr = Field(alias="targetType")
    """The target type."""

    target_name: Optional[str] = Field(default=UNSET, alias="targetName")
    """The target name."""


class LogTargetDict(TypedDict):
    target_type: TargetTypeOrStr
    target_name: NotRequired[str]
