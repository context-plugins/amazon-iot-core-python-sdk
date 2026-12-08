from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .command_parameter import CommandParameter, CommandParameterDict
from .command_payload import CommandPayload, CommandPayloadDict
from .command_preprocessor import CommandPreprocessor, CommandPreprocessorDict
from .enums.namespace_commands_request import NamespaceCommandsRequestOrStr
from .tag_model import TagModel, TagModelDict


class CommandsRequest(SdkBaseModel):
    namespace: Optional[NamespaceCommandsRequestOrStr] = UNSET
    """The namespace of the command. The MQTT reserved topics and validations will be used for command executions
    according to the namespace setting."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The user-friendly name in the console for the command. This name doesn't have to be unique. You can update the
    user-friendly name after you define it."""

    description: Optional[str] = UNSET
    """A short text decription of the command."""

    payload: Optional[CommandPayload] = UNSET
    payload_template: Optional[str] = Field(default=UNSET, alias="payloadTemplate")
    """The payload template for the dynamic command. This parameter is required for dynamic commands where the command
    execution placeholders are supplied either from mandatoryParameters or when StartCommandExecution is invoked."""

    preprocessor: Optional[CommandPreprocessor] = UNSET
    mandatory_parameters: Optional[list[CommandParameter]] = Field(default=UNSET, alias="mandatoryParameters")
    """A list of parameters that are used by StartCommandExecution API for execution payload generation."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role that you must provide when using the AWS-IoT-FleetWise namespace. The role grants IoT Device
    Management the permission to access IoT FleetWise resources for generating the payload for the command. This field
    is not supported when you use the AWS-IoT namespace."""

    tags: Optional[list[TagModel]] = UNSET
    """Name-value pairs that are used as metadata to manage a command."""


class CommandsRequestDict(TypedDict):
    namespace: NotRequired[NamespaceCommandsRequestOrStr]
    display_name: NotRequired[str]
    description: NotRequired[str]
    payload: NotRequired[CommandPayloadDict]
    payload_template: NotRequired[str]
    preprocessor: NotRequired[CommandPreprocessorDict]
    mandatory_parameters: NotRequired[list[CommandParameterDict]]
    role_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
