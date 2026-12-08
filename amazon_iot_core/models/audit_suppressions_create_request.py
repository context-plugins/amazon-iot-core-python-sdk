from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class AuditSuppressionsCreateRequest(SdkBaseModel):
    check_name: str = Field(alias="checkName")
    resource_identifier: ResourceIdentifier = Field(alias="resourceIdentifier")
    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationDate")
    """The epoch timestamp in seconds at which this suppression expires."""

    suppress_indefinitely: Optional[bool] = Field(default=UNSET, alias="suppressIndefinitely")
    """Indicates whether a suppression should exist indefinitely or not."""

    description: Optional[str] = UNSET
    """The description of the audit suppression."""

    client_request_token: str = Field(alias="clientRequestToken")
    """Each audit supression must have a unique client request token. If you try to create a new audit suppression with
    the same token as one that already exists, an exception occurs. If you omit this value, Amazon Web Services SDKs
    will automatically generate a unique client request."""


class AuditSuppressionsCreateRequestDict(TypedDict):
    check_name: str
    resource_identifier: ResourceIdentifierDict
    expiration_date: NotRequired[RFC3339DateTime]
    suppress_indefinitely: NotRequired[bool]
    description: NotRequired[str]
    client_request_token: str
