from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_case_run import TestCaseRun, TestCaseRunDict


class GroupResult(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="groupId")
    """Group result ID."""

    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    """Group Result Name."""

    tests: Optional[list[TestCaseRun]] = UNSET
    """Tests under Group Result."""


class GroupResultDict(TypedDict):
    group_id: NotRequired[str]
    group_name: NotRequired[str]
    tests: NotRequired[list[TestCaseRunDict]]
