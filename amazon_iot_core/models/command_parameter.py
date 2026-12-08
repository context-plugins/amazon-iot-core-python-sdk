from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .command_parameter_value import CommandParameterValue, CommandParameterValueDict
from .command_parameter_value_condition import CommandParameterValueCondition, CommandParameterValueConditionDict
from .enums.type import TypeOrStr


class CommandParameter(SdkBaseModel):
    name: str
    """The name of a specific parameter used in a command and command execution."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of the command parameter."""

    value: Optional[CommandParameterValue] = UNSET
    default_value: Optional[CommandParameterValue] = Field(default=UNSET, alias="defaultValue")
    value_conditions: Optional[list[CommandParameterValueCondition]] = Field(default=UNSET, alias="valueConditions")
    """The list of conditions that a command parameter value must satisfy to create a command execution."""

    description: Optional[str] = UNSET
    """The description of the command parameter."""


class CommandParameterDict(TypedDict):
    name: str
    type_: NotRequired[TypeOrStr]
    value: NotRequired[CommandParameterValueDict]
    default_value: NotRequired[CommandParameterValueDict]
    value_conditions: NotRequired[list[CommandParameterValueConditionDict]]
    description: NotRequired[str]
