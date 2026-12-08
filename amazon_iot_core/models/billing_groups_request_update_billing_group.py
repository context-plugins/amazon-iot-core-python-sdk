from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_group_properties import BillingGroupProperties, BillingGroupPropertiesDict


class BillingGroupsRequestUpdateBillingGroup(SdkBaseModel):
    billing_group_properties: BillingGroupProperties = Field(alias="billingGroupProperties")
    expected_version: Optional[int] = Field(default=UNSET, alias="expectedVersion")
    """The expected version of the billing group. If the version of the billing group does not match the expected
    version specified in the request, the UpdateBillingGroup request is rejected with a VersionConflictException."""


class BillingGroupsRequestUpdateBillingGroupDict(TypedDict):
    billing_group_properties: BillingGroupPropertiesDict
    expected_version: NotRequired[int]
