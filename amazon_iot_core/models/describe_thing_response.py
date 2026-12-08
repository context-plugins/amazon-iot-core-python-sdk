from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeThingResponse(SdkBaseModel):
    default_client_id: Optional[str] = Field(default=UNSET, alias="defaultClientId")
    """The default MQTT client ID. For a typical device, the thing name is also used as the default MQTT client ID.
    Although we don’t require a mapping between a thing's registry name and its use of MQTT client IDs, certificates, or
    shadow state, we recommend that you choose a thing name and use it as the MQTT client ID for the registry and the
    Device Shadow service. This lets you better organize your IoT fleet without removing the flexibility of the
    underlying device certificate model or shadows."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing."""

    thing_id: Optional[str] = Field(default=UNSET, alias="thingId")
    """The ID of the thing to describe."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the thing to describe."""

    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    """The thing type name."""

    attributes: Optional[dict[str, str]] = UNSET
    """The thing attributes."""

    version: Optional[int] = UNSET
    """The current version of the thing record in the registry. To avoid unintentional changes to the information in the
    registry, you can pass the version information in the expectedVersion parameter of the UpdateThing and DeleteThing
    calls."""

    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    """The name of the billing group the thing belongs to."""


class DescribeThingResponseDict(TypedDict):
    default_client_id: NotRequired[str]
    thing_name: NotRequired[str]
    thing_id: NotRequired[str]
    thing_arn: NotRequired[str]
    thing_type_name: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    version: NotRequired[int]
    billing_group_name: NotRequired[str]
