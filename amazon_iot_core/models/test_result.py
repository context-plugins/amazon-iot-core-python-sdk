from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_result import GroupResult, GroupResultDict


class TestResult(SdkBaseModel):
    groups: Optional[list[GroupResult]] = UNSET
    """Show each group of test results."""


class TestResultDict(TypedDict):
    groups: NotRequired[list[GroupResultDict]]
