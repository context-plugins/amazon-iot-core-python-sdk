from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .semtech_gnss_detail import SemtechGnssDetail, SemtechGnssDetailDict


class PositionSolverDetails(SdkBaseModel):
    semtech_gnss: Optional[SemtechGnssDetail] = Field(default=UNSET, alias="SemtechGnss")


class PositionSolverDetailsDict(TypedDict):
    semtech_gnss: NotRequired[SemtechGnssDetailDict]
