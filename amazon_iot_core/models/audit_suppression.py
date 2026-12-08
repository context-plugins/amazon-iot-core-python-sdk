from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class AuditSuppression(SdkBaseModel):
    check_name: str = Field(alias="checkName")
    resource_identifier: ResourceIdentifier = Field(alias="resourceIdentifier")
    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationDate")
    """The expiration date (epoch timestamp in seconds) that you want the suppression to adhere to."""

    suppress_indefinitely: Optional[bool] = Field(default=UNSET, alias="suppressIndefinitely")
    """Indicates whether a suppression should exist indefinitely or not."""

    description: Optional[str] = UNSET
    """The description of the audit suppression."""


class AuditSuppressionDict(TypedDict):
    check_name: str
    resource_identifier: ResourceIdentifierDict
    expiration_date: NotRequired[RFC3339DateTime]
    suppress_indefinitely: NotRequired[bool]
    description: NotRequired[str]
