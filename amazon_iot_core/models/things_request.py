from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_payload import AttributePayload, AttributePayloadDict


class ThingsRequest(SdkBaseModel):
    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    """The name of the thing type associated with the new thing."""

    attribute_payload: Optional[AttributePayload] = Field(default=UNSET, alias="attributePayload")
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    """The name of the billing group the thing will be added to."""


class ThingsRequestDict(TypedDict):
    thing_type_name: NotRequired[str]
    attribute_payload: NotRequired[AttributePayloadDict]
    billing_group_name: NotRequired[str]
