from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_group_metadata import BillingGroupMetadata, BillingGroupMetadataDict
from .billing_group_properties import BillingGroupProperties, BillingGroupPropertiesDict


class DescribeBillingGroupResponse(SdkBaseModel):
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    """The name of the billing group."""

    billing_group_id: Optional[str] = Field(default=UNSET, alias="billingGroupId")
    """The ID of the billing group."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="billingGroupArn")
    """The ARN of the billing group."""

    version: Optional[int] = UNSET
    """The version of the billing group."""

    billing_group_properties: Optional[BillingGroupProperties] = Field(default=UNSET, alias="billingGroupProperties")
    billing_group_metadata: Optional[BillingGroupMetadata] = Field(default=UNSET, alias="billingGroupMetadata")


class DescribeBillingGroupResponseDict(TypedDict):
    billing_group_name: NotRequired[str]
    billing_group_id: NotRequired[str]
    billing_group_arn: NotRequired[str]
    version: NotRequired[int]
    billing_group_properties: NotRequired[BillingGroupPropertiesDict]
    billing_group_metadata: NotRequired[BillingGroupMetadataDict]
