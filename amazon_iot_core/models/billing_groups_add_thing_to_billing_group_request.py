from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingGroupsAddThingToBillingGroupRequest(SdkBaseModel):
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    """The name of the billing group. This call is asynchronous. It might take several seconds for the detachment to
    propagate."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="billingGroupArn")
    """The ARN of the billing group."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing to be added to the billing group."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the thing to be added to the billing group."""


class BillingGroupsAddThingToBillingGroupRequestDict(TypedDict):
    billing_group_name: NotRequired[str]
    billing_group_arn: NotRequired[str]
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
