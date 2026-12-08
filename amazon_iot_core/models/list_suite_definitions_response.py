from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suite_definition_information import SuiteDefinitionInformation, SuiteDefinitionInformationDict


class ListSuiteDefinitionsResponse(SdkBaseModel):
    suite_definition_information_list: Optional[list[SuiteDefinitionInformation]] = Field(
        default=UNSET, alias="suiteDefinitionInformationList"
    )
    """An array of objects that provide summaries of information about the suite definitions in the list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used to get the next set of results."""


class ListSuiteDefinitionsResponseDict(TypedDict):
    suite_definition_information_list: NotRequired[list[SuiteDefinitionInformationDict]]
    next_token: NotRequired[str]
