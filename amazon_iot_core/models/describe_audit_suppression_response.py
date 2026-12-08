from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class DescribeAuditSuppressionResponse(SdkBaseModel):
    check_name: Optional[str] = Field(default=UNSET, alias="checkName")
    resource_identifier: Optional[ResourceIdentifier] = Field(default=UNSET, alias="resourceIdentifier")
    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationDate")
    """The epoch timestamp in seconds at which this suppression expires."""

    suppress_indefinitely: Optional[bool] = Field(default=UNSET, alias="suppressIndefinitely")
    """Indicates whether a suppression should exist indefinitely or not."""

    description: Optional[str] = UNSET
    """The description of the audit suppression."""


class DescribeAuditSuppressionResponseDict(TypedDict):
    check_name: NotRequired[str]
    resource_identifier: NotRequired[ResourceIdentifierDict]
    expiration_date: NotRequired[RFC3339DateTime]
    suppress_indefinitely: NotRequired[bool]
    description: NotRequired[str]
