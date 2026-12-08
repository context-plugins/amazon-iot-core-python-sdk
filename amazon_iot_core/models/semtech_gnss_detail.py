from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.fec import FecOrStr
from .enums.provider import ProviderOrStr
from .enums.status_aws_io_t_position_configurations_api import StatusAwsIoTPositionConfigurationsApiOrStr
from .enums.type_aws_io_t_position_configurations_api import TypeAwsIoTPositionConfigurationsApiOrStr


class SemtechGnssDetail(SdkBaseModel):
    provider: Optional[ProviderOrStr] = Field(default=UNSET, alias="Provider")
    """The vendor of the solver object."""

    type_: Optional[TypeAwsIoTPositionConfigurationsApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of positioning solver used."""

    status: Optional[StatusAwsIoTPositionConfigurationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status indicating whether the solver is enabled."""

    fec: Optional[FecOrStr] = Field(default=UNSET, alias="Fec")
    """Whether forward error correction is enabled."""


class SemtechGnssDetailDict(TypedDict):
    provider: NotRequired[ProviderOrStr]
    type_: NotRequired[TypeAwsIoTPositionConfigurationsApiOrStr]
    status: NotRequired[StatusAwsIoTPositionConfigurationsApiOrStr]
    fec: NotRequired[FecOrStr]
