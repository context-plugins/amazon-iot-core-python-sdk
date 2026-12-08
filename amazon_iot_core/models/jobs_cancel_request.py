from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobsCancelRequest(SdkBaseModel):
    reason_code: Optional[str] = Field(default=UNSET, alias="reasonCode")
    """(Optional)A reason code string that explains why the job was canceled."""

    comment: Optional[str] = UNSET
    """An optional comment string describing why the job was canceled."""


class JobsCancelRequestDict(TypedDict):
    reason_code: NotRequired[str]
    comment: NotRequired[str]
