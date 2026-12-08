from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.fec import FecOrStr
from .enums.status_aws_io_t_position_configurations_api import StatusAwsIoTPositionConfigurationsApiOrStr


class SemtechGnssConfiguration(SdkBaseModel):
    status: StatusAwsIoTPositionConfigurationsApiOrStr = Field(alias="Status")
    """The status indicating whether the solver is enabled."""

    fec: FecOrStr = Field(alias="Fec")
    """Whether forward error correction is enabled."""


class SemtechGnssConfigurationDict(TypedDict):
    status: StatusAwsIoTPositionConfigurationsApiOrStr
    fec: FecOrStr
