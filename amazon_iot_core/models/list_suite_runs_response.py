from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suite_run_information import SuiteRunInformation, SuiteRunInformationDict


class ListSuiteRunsResponse(SdkBaseModel):
    suite_runs_list: Optional[list[SuiteRunInformation]] = Field(default=UNSET, alias="suiteRunsList")
    """An array of objects that provide summaries of information about the suite runs in the list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next set of results."""


class ListSuiteRunsResponseDict(TypedDict):
    suite_runs_list: NotRequired[list[SuiteRunInformationDict]]
    next_token: NotRequired[str]
