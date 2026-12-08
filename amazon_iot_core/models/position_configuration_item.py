from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_aws_io_t_position_configurations_api import ResourceTypeAwsIoTPositionConfigurationsApiOrStr
from .position_solver_details import PositionSolverDetails, PositionSolverDetailsDict


class PositionConfigurationItem(SdkBaseModel):
    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """Resource identifier for the position configuration."""

    resource_type: Optional[ResourceTypeAwsIoTPositionConfigurationsApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """Resource type of the resource for the position configuration."""

    solvers: Optional[PositionSolverDetails] = Field(default=UNSET, alias="Solvers")
    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The position data destination that describes the AWS IoT rule that processes the device's position data for use
    by AWS IoT Core for LoRaWAN."""


class PositionConfigurationItemDict(TypedDict):
    resource_identifier: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAwsIoTPositionConfigurationsApiOrStr]
    solvers: NotRequired[PositionSolverDetailsDict]
    destination: NotRequired[str]
