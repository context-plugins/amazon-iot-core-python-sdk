from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class NonCompliantResource(SdkBaseModel):
    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of the noncompliant resource."""

    resource_identifier: Optional[ResourceIdentifier] = Field(default=UNSET, alias="resourceIdentifier")
    additional_info: Optional[dict[str, str]] = Field(default=UNSET, alias="additionalInfo")
    """Other information about the noncompliant resource."""


class NonCompliantResourceDict(TypedDict):
    resource_type: NotRequired[ResourceTypeOrStr]
    resource_identifier: NotRequired[ResourceIdentifierDict]
    additional_info: NotRequired[dict[str, str]]
