from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanServiceProfile(SdkBaseModel):
    add_gw_metadata: Optional[bool] = Field(default=UNSET, alias="AddGwMetadata")
    """The AddGWMetaData value."""

    dr_min: Optional[int] = Field(default=UNSET, alias="DrMin")
    """The DrMin value."""

    dr_max: Optional[int] = Field(default=UNSET, alias="DrMax")
    """The DrMax value."""

    pr_allowed: Optional[bool] = Field(default=UNSET, alias="PrAllowed")
    """The PRAllowed value that describes whether passive roaming is allowed."""

    ra_allowed: Optional[bool] = Field(default=UNSET, alias="RaAllowed")
    """The RAAllowed value that describes whether roaming activation is allowed."""

    tx_power_index_min: Optional[int] = Field(default=UNSET, alias="TxPowerIndexMin")
    """The Transmit Power Index minimum. Default: 0"""

    tx_power_index_max: Optional[int] = Field(default=UNSET, alias="TxPowerIndexMax")
    """The Transmit Power Index maximum. Default: 15"""

    nb_trans_min: Optional[int] = Field(default=UNSET, alias="NbTransMin")
    """The minimum number of transmissions. Default: 0"""

    nb_trans_max: Optional[int] = Field(default=UNSET, alias="NbTransMax")
    """The maximum number of transmissions. Default: 3"""


class LoRaWanServiceProfileDict(TypedDict):
    add_gw_metadata: NotRequired[bool]
    dr_min: NotRequired[int]
    dr_max: NotRequired[int]
    pr_allowed: NotRequired[bool]
    ra_allowed: NotRequired[bool]
    tx_power_index_min: NotRequired[int]
    tx_power_index_max: NotRequired[int]
    nb_trans_min: NotRequired[int]
    nb_trans_max: NotRequired[int]
