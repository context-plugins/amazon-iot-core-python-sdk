from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCommandResponse(SdkBaseModel):
    command_id: Optional[str] = Field(default=UNSET, alias="commandId")
    """The unique identifier for the command."""

    command_arn: Optional[str] = Field(default=UNSET, alias="commandArn")
    """The Amazon Resource Number (ARN) of the command. For example, arn:aws:iot:::command/"""


class CreateCommandResponseDict(TypedDict):
    command_id: NotRequired[str]
    command_arn: NotRequired[str]
