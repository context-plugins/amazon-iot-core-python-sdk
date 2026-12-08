from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .semtech_gnss_configuration import SemtechGnssConfiguration, SemtechGnssConfigurationDict


class PositionSolverConfigurations(SdkBaseModel):
    semtech_gnss: Optional[SemtechGnssConfiguration] = Field(default=UNSET, alias="SemtechGnss")


class PositionSolverConfigurationsDict(TypedDict):
    semtech_gnss: NotRequired[SemtechGnssConfigurationDict]
