from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobExecutionStatusDetails(SdkBaseModel):
    details_map: Optional[dict[str, str]] = Field(default=UNSET, alias="detailsMap")
    """The job execution status."""


class JobExecutionStatusDetailsDict(TypedDict):
    details_map: NotRequired[dict[str, str]]
