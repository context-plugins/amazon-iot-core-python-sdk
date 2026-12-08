from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sbom_validation_result_summary import SbomValidationResultSummary, SbomValidationResultSummaryDict


class ListSbomValidationResultsResponse(SdkBaseModel):
    validation_result_summaries: Optional[list[SbomValidationResultSummary]] = Field(
        default=UNSET, alias="validationResultSummaries"
    )
    """A summary of the validation results for each software bill of materials attached to a software package
    version."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListSbomValidationResultsResponseDict(TypedDict):
    validation_result_summaries: NotRequired[list[SbomValidationResultSummaryDict]]
    next_token: NotRequired[str]
