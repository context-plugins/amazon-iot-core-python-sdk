from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_name_and_arn import GroupNameAndArn, GroupNameAndArnDict


class ListBillingGroupsResponse(SdkBaseModel):
    billing_groups: Optional[list[GroupNameAndArn]] = Field(default=UNSET, alias="billingGroups")
    """The list of billing groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListBillingGroupsResponseDict(TypedDict):
    billing_groups: NotRequired[list[GroupNameAndArnDict]]
    next_token: NotRequired[str]
