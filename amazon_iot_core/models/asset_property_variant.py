from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssetPropertyVariant(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """Optional. The string value of the value entry. Accepts substitution templates."""

    integer_value: Optional[str] = Field(default=UNSET, alias="integerValue")
    """Optional. A string that contains the integer value of the value entry. Accepts substitution templates."""

    double_value: Optional[str] = Field(default=UNSET, alias="doubleValue")
    """Optional. A string that contains the double value of the value entry. Accepts substitution templates."""

    boolean_value: Optional[str] = Field(default=UNSET, alias="booleanValue")
    """Optional. A string that contains the boolean value (true or false) of the value entry. Accepts substitution
    templates."""


class AssetPropertyVariantDict(TypedDict):
    string_value: NotRequired[str]
    integer_value: NotRequired[str]
    double_value: NotRequired[str]
    boolean_value: NotRequired[str]
