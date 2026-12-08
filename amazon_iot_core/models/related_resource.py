from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_related_resource import ResourceTypeRelatedResourceOrStr
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class RelatedResource(SdkBaseModel):
    resource_type: Optional[ResourceTypeRelatedResourceOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resource."""

    resource_identifier: Optional[ResourceIdentifier] = Field(default=UNSET, alias="resourceIdentifier")
    additional_info: Optional[dict[str, str]] = Field(default=UNSET, alias="additionalInfo")
    """Other information about the resource."""


class RelatedResourceDict(TypedDict):
    resource_type: NotRequired[ResourceTypeRelatedResourceOrStr]
    resource_identifier: NotRequired[ResourceIdentifierDict]
    additional_info: NotRequired[dict[str, str]]
