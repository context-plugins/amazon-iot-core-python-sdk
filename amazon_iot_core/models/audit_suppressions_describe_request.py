from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class AuditSuppressionsDescribeRequest(SdkBaseModel):
    check_name: str = Field(alias="checkName")
    resource_identifier: ResourceIdentifier = Field(alias="resourceIdentifier")


class AuditSuppressionsDescribeRequestDict(TypedDict):
    check_name: str
    resource_identifier: ResourceIdentifierDict
