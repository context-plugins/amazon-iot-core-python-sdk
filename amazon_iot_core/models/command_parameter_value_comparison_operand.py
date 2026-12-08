from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .command_parameter_value_number_range import CommandParameterValueNumberRange, CommandParameterValueNumberRangeDict


class CommandParameterValueComparisonOperand(SdkBaseModel):
    number: Optional[str] = UNSET
    """An operand of number value type, defined as a string."""

    numbers: Optional[list[str]] = UNSET
    """A List of operands of numerical value type, defined as strings."""

    string: Optional[str] = UNSET
    """An operand of string value type."""

    strings: Optional[list[str]] = UNSET
    """A List of operands of string value type."""

    number_range: Optional[CommandParameterValueNumberRange] = Field(default=UNSET, alias="numberRange")


class CommandParameterValueComparisonOperandDict(TypedDict):
    number: NotRequired[str]
    numbers: NotRequired[list[str]]
    string: NotRequired[str]
    strings: NotRequired[list[str]]
    number_range: NotRequired[CommandParameterValueNumberRangeDict]
