from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeFilter(SdkBaseModel):
    after: Optional[str] = UNSET
    """Filter to display command executions that started or completed only after a particular date and time."""

    before: Optional[str] = UNSET
    """Filter to display command executions that started or completed only before a particular date and time."""


class TimeFilterDict(TypedDict):
    after: NotRequired[str]
    before: NotRequired[str]
