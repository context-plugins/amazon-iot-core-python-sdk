from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateBillingGroupResponse(SdkBaseModel):
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    """The name you gave to the billing group."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="billingGroupArn")
    """The ARN of the billing group."""

    billing_group_id: Optional[str] = Field(default=UNSET, alias="billingGroupId")
    """The ID of the billing group."""


class CreateBillingGroupResponseDict(TypedDict):
    billing_group_name: NotRequired[str]
    billing_group_arn: NotRequired[str]
    billing_group_id: NotRequired[str]
