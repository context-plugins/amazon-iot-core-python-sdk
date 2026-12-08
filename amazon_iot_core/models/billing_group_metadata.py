from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class BillingGroupMetadata(SdkBaseModel):
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the billing group was created."""


class BillingGroupMetadataDict(TypedDict):
    creation_date: NotRequired[RFC3339DateTime]
