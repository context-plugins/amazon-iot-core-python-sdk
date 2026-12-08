from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket import Bucket, BucketDict


class GetBucketsAggregationResponse(SdkBaseModel):
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")
    """The total number of things that fit the query string criteria."""

    buckets: Optional[list[Bucket]] = UNSET
    """The main part of the response with a list of buckets. Each bucket contains a keyValue and a count. keyValue: The
    aggregation field value counted for the particular bucket. count: The number of documents that have that value."""


class GetBucketsAggregationResponseDict(TypedDict):
    total_count: NotRequired[int]
    buckets: NotRequired[list[BucketDict]]
