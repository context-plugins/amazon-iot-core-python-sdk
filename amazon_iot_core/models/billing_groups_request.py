from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_group_properties import BillingGroupProperties, BillingGroupPropertiesDict
from .tag_model import TagModel, TagModelDict


class BillingGroupsRequest(SdkBaseModel):
    billing_group_properties: Optional[BillingGroupProperties] = Field(default=UNSET, alias="billingGroupProperties")
    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the billing group."""


class BillingGroupsRequestDict(TypedDict):
    billing_group_properties: NotRequired[BillingGroupPropertiesDict]
    tags: NotRequired[list[TagModelDict]]
