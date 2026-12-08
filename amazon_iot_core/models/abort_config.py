from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .abort_criteria import AbortCriteria, AbortCriteriaDict


class AbortConfig(SdkBaseModel):
    criteria_list: list[AbortCriteria] = Field(alias="criteriaList")
    """The list of criteria that determine when and how to abort the job."""


class AbortConfigDict(TypedDict):
    criteria_list: list[AbortCriteriaDict]
