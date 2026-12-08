from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TermsAggregation(SdkBaseModel):
    max_buckets: Optional[int] = Field(default=UNSET, alias="maxBuckets")
    """The number of buckets to return in the response. Default to 10."""


class TermsAggregationDict(TypedDict):
    max_buckets: NotRequired[int]
