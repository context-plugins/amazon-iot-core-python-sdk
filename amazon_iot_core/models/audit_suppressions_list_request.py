from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class AuditSuppressionsListRequest(SdkBaseModel):
    check_name: Optional[str] = Field(default=UNSET, alias="checkName")
    resource_identifier: Optional[ResourceIdentifier] = Field(default=UNSET, alias="resourceIdentifier")
    ascending_order: Optional[bool] = Field(default=UNSET, alias="ascendingOrder")
    """Determines whether suppressions are listed in ascending order by expiration date or not. If parameter isn't
    provided, ascendingOrder=true."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return at one time. The default is 25."""


class AuditSuppressionsListRequestDict(TypedDict):
    check_name: NotRequired[str]
    resource_identifier: NotRequired[ResourceIdentifierDict]
    ascending_order: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
