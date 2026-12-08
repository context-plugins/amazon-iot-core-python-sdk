from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .command_parameter_value_comparison_operand import (
    CommandParameterValueComparisonOperand,
    CommandParameterValueComparisonOperandDict,
)
from .enums.comparison_operator_aws_io_t_commands_api import ComparisonOperatorAwsIoTCommandsApiOrStr


class CommandParameterValueCondition(SdkBaseModel):
    comparison_operator: ComparisonOperatorAwsIoTCommandsApiOrStr = Field(alias="comparisonOperator")
    """The comparison operator for the command parameter. IN_RANGE, and NOT_IN_RANGE operators include boundary
    values."""

    operand: CommandParameterValueComparisonOperand


class CommandParameterValueConditionDict(TypedDict):
    comparison_operator: ComparisonOperatorAwsIoTCommandsApiOrStr
    operand: CommandParameterValueComparisonOperandDict
