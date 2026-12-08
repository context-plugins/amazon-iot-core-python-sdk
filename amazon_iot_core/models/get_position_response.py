from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accuracy import Accuracy, AccuracyDict
from .enums.solver_provider import SolverProviderOrStr
from .enums.solver_type import SolverTypeOrStr


class GetPositionResponse(SdkBaseModel):
    position: Optional[list[float]] = Field(default=UNSET, alias="Position")
    """The position information of the resource."""

    accuracy: Optional[Accuracy] = Field(default=UNSET, alias="Accuracy")
    solver_type: Optional[SolverTypeOrStr] = Field(default=UNSET, alias="SolverType")
    """The type of solver used to identify the position of the resource."""

    solver_provider: Optional[SolverProviderOrStr] = Field(default=UNSET, alias="SolverProvider")
    """The vendor of the positioning solver."""

    solver_version: Optional[str] = Field(default=UNSET, alias="SolverVersion")
    """The version of the positioning solver."""

    timestamp: Optional[str] = Field(default=UNSET, alias="Timestamp")
    """The timestamp at which the device's position was determined."""


class GetPositionResponseDict(TypedDict):
    position: NotRequired[list[float]]
    accuracy: NotRequired[AccuracyDict]
    solver_type: NotRequired[SolverTypeOrStr]
    solver_provider: NotRequired[SolverProviderOrStr]
    solver_version: NotRequired[str]
    timestamp: NotRequired[str]
