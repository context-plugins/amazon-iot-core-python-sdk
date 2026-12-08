from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CommandExecutionResult(SdkBaseModel):
    s: Optional[str] = Field(default=UNSET, alias="S")
    """An attribute of type String. For example: "S": "Hello"
    """

    b: Optional[bool] = Field(default=UNSET, alias="B")
    """An attribute of type Boolean. For example: "BOOL": true"""

    bin: Optional[str] = Field(default=UNSET, alias="BIN")
    """An attribute of type Binary."""


class CommandExecutionResultDict(TypedDict):
    s: NotRequired[str]
    b: NotRequired[bool]
    bin: NotRequired[str]
