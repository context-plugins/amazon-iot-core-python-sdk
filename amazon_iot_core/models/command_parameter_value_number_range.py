from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CommandParameterValueNumberRange(SdkBaseModel):
    min: str
    """The minimum value of a numerical range of a command parameter value."""

    max: str
    """The maximum value of a numerical range of a command parameter value."""


class CommandParameterValueNumberRangeDict(TypedDict):
    min: str
    max: str
