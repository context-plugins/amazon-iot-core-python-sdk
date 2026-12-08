from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingGroupProperties(SdkBaseModel):
    billing_group_description: Optional[str] = Field(default=UNSET, alias="billingGroupDescription")
    """The description of the billing group."""


class BillingGroupPropertiesDict(TypedDict):
    billing_group_description: NotRequired[str]
