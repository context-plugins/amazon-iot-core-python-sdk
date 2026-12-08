from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingAttribute(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing."""

    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    """The name of the thing type, if the thing has been associated with a type."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The thing ARN."""

    attributes: Optional[dict[str, str]] = UNSET
    """A list of thing attributes which are name-value pairs."""

    version: Optional[int] = UNSET
    """The version of the thing record in the registry."""


class ThingAttributeDict(TypedDict):
    thing_name: NotRequired[str]
    thing_type_name: NotRequired[str]
    thing_arn: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    version: NotRequired[int]
