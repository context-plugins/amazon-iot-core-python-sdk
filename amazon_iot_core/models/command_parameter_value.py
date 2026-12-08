from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CommandParameterValue(SdkBaseModel):
    s: Optional[str] = Field(default=UNSET, alias="S")
    """An attribute of type String. For example: "S": "Hello"
    """

    b: Optional[bool] = Field(default=UNSET, alias="B")
    """An attribute of type Boolean. For example: "BOOL": true"""

    i: Optional[int] = Field(default=UNSET, alias="I")
    """An attribute of type Integer (Thirty-Two Bits)."""

    l_: Optional[int] = Field(default=UNSET, alias="L")
    """An attribute of type Long."""

    d: Optional[float] = Field(default=UNSET, alias="D")
    """An attribute of type Double (Sixty-Four Bits)."""

    bin: Optional[str] = Field(default=UNSET, alias="BIN")
    """An attribute of type Binary. For example: "B": "dGhpcyB0ZXh0IGlzIGJhc2U2NC1lbmNvZGVk"
    """

    ul: Optional[str] = Field(default=UNSET, alias="UL")
    """An attribute of type unsigned long."""


class CommandParameterValueDict(TypedDict):
    s: NotRequired[str]
    b: NotRequired[bool]
    i: NotRequired[int]
    l_: NotRequired[int]
    d: NotRequired[float]
    bin: NotRequired[str]
    ul: NotRequired[str]
