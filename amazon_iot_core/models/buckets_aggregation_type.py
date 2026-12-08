from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .terms_aggregation import TermsAggregation, TermsAggregationDict


class BucketsAggregationType(SdkBaseModel):
    terms_aggregation: Optional[TermsAggregation] = Field(default=UNSET, alias="termsAggregation")


class BucketsAggregationTypeDict(TypedDict):
    terms_aggregation: NotRequired[TermsAggregationDict]
