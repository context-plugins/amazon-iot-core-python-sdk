from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingGroupsRemoveThingFromBillingGroupRequest(SdkBaseModel):
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    """The name of the billing group."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="billingGroupArn")
    """The ARN of the billing group."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing to be removed from the billing group."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the thing to be removed from the billing group."""


class BillingGroupsRemoveThingFromBillingGroupRequestDict(TypedDict):
    billing_group_name: NotRequired[str]
    billing_group_arn: NotRequired[str]
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
