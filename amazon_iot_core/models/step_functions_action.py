from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepFunctionsAction(SdkBaseModel):
    execution_name_prefix: Optional[str] = Field(default=UNSET, alias="executionNamePrefix")
    """(Optional) A name will be given to the state machine execution consisting of this prefix followed by a UUID. Step
    Functions automatically creates a unique name for each state machine execution if one is not provided."""

    state_machine_name: str = Field(alias="stateMachineName")
    """The name of the Step Functions state machine whose execution will be started."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the role that grants IoT permission to start execution of a state machine
    ("Action":"states:StartExecution")."""


class StepFunctionsActionDict(TypedDict):
    execution_name_prefix: NotRequired[str]
    state_machine_name: str
    role_arn: str
