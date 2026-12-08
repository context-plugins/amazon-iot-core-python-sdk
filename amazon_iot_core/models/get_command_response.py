from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .command_parameter import CommandParameter, CommandParameterDict
from .command_payload import CommandPayload, CommandPayloadDict
from .command_preprocessor import CommandPreprocessor, CommandPreprocessorDict
from .enums.namespace import NamespaceOrStr


class GetCommandResponse(SdkBaseModel):
    command_id: Optional[str] = Field(default=UNSET, alias="commandId")
    """The unique identifier of the command."""

    command_arn: Optional[str] = Field(default=UNSET, alias="commandArn")
    """The Amazon Resource Number (ARN) of the command. For example, arn:aws:iot:::command/"""

    namespace: Optional[NamespaceOrStr] = UNSET
    """The namespace of the command."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The user-friendly name in the console for the command."""

    description: Optional[str] = UNSET
    """A short text description of the command."""

    mandatory_parameters: Optional[list[CommandParameter]] = Field(default=UNSET, alias="mandatoryParameters")
    """A list of parameters for the command created."""

    payload: Optional[CommandPayload] = UNSET
    payload_template: Optional[str] = Field(default=UNSET, alias="payloadTemplate")
    """The payload template for the dynamic command."""

    preprocessor: Optional[CommandPreprocessor] = UNSET
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role that you provided when creating the command with AWS-IoT-FleetWise as the namespace."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp, when the command was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp, when the command was last updated."""

    deprecated: Optional[bool] = UNSET
    """Indicates whether the command has been deprecated."""

    pending_deletion: Optional[bool] = Field(default=UNSET, alias="pendingDeletion")
    """Indicates whether the command is being deleted."""


class GetCommandResponseDict(TypedDict):
    command_id: NotRequired[str]
    command_arn: NotRequired[str]
    namespace: NotRequired[NamespaceOrStr]
    display_name: NotRequired[str]
    description: NotRequired[str]
    mandatory_parameters: NotRequired[list[CommandParameterDict]]
    payload: NotRequired[CommandPayloadDict]
    payload_template: NotRequired[str]
    preprocessor: NotRequired[CommandPreprocessorDict]
    role_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    deprecated: NotRequired[bool]
    pending_deletion: NotRequired[bool]
