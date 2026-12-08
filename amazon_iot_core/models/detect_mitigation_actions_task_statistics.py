from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectMitigationActionsTaskStatistics(SdkBaseModel):
    actions_executed: Optional[int] = Field(default=UNSET, alias="actionsExecuted")
    """The actions that were performed."""

    actions_skipped: Optional[int] = Field(default=UNSET, alias="actionsSkipped")
    """The actions that were skipped."""

    actions_failed: Optional[int] = Field(default=UNSET, alias="actionsFailed")
    """The actions that failed."""


class DetectMitigationActionsTaskStatisticsDict(TypedDict):
    actions_executed: NotRequired[int]
    actions_skipped: NotRequired[int]
    actions_failed: NotRequired[int]
