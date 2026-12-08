from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .position_solver_configurations import PositionSolverConfigurations, PositionSolverConfigurationsDict


class PositionConfigurationsRequest(SdkBaseModel):
    solvers: Optional[PositionSolverConfigurations] = Field(default=UNSET, alias="Solvers")
    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The position data destination that describes the AWS IoT rule that processes the device's position data for use
    by AWS IoT Core for LoRaWAN."""


class PositionConfigurationsRequestDict(TypedDict):
    solvers: NotRequired[PositionSolverConfigurationsDict]
    destination: NotRequired[str]
