from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MulticastGroupByFuotaTask(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")


class MulticastGroupByFuotaTaskDict(TypedDict):
    id: NotRequired[str]
