from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanGetServiceProfileInfo(SdkBaseModel):
    ul_rate: Optional[int] = Field(default=UNSET, alias="UlRate")
    """The ULRate value."""

    ul_bucket_size: Optional[int] = Field(default=UNSET, alias="UlBucketSize")
    """The ULBucketSize value."""

    ul_rate_policy: Optional[str] = Field(default=UNSET, alias="UlRatePolicy")
    """The ULRatePolicy value."""

    dl_rate: Optional[int] = Field(default=UNSET, alias="DlRate")
    """The DLRate value."""

    dl_bucket_size: Optional[int] = Field(default=UNSET, alias="DlBucketSize")
    """The DLBucketSize value."""

    dl_rate_policy: Optional[str] = Field(default=UNSET, alias="DlRatePolicy")
    """The DLRatePolicy value."""

    add_gw_metadata: Optional[bool] = Field(default=UNSET, alias="AddGwMetadata")
    """The AddGWMetaData value."""

    dev_status_req_freq: Optional[int] = Field(default=UNSET, alias="DevStatusReqFreq")
    """The DevStatusReqFreq value."""

    report_dev_status_battery: Optional[bool] = Field(default=UNSET, alias="ReportDevStatusBattery")
    """The ReportDevStatusBattery value."""

    report_dev_status_margin: Optional[bool] = Field(default=UNSET, alias="ReportDevStatusMargin")
    """The ReportDevStatusMargin value."""

    dr_min: Optional[int] = Field(default=UNSET, alias="DrMin")
    """The DRMin value."""

    dr_max: Optional[int] = Field(default=UNSET, alias="DrMax")
    """The DRMax value."""

    channel_mask: Optional[str] = Field(default=UNSET, alias="ChannelMask")
    """The ChannelMask value."""

    pr_allowed: Optional[bool] = Field(default=UNSET, alias="PrAllowed")
    """The PRAllowed value that describes whether passive roaming is allowed."""

    hr_allowed: Optional[bool] = Field(default=UNSET, alias="HrAllowed")
    """The HRAllowed value that describes whether handover roaming is allowed."""

    ra_allowed: Optional[bool] = Field(default=UNSET, alias="RaAllowed")
    """The RAAllowed value that describes whether roaming activation is allowed."""

    nwk_geo_loc: Optional[bool] = Field(default=UNSET, alias="NwkGeoLoc")
    """The NwkGeoLoc value."""

    target_per: Optional[int] = Field(default=UNSET, alias="TargetPer")
    """The TargetPER value."""

    min_gw_diversity: Optional[int] = Field(default=UNSET, alias="MinGwDiversity")
    """The MinGwDiversity value."""

    tx_power_index_min: Optional[int] = Field(default=UNSET, alias="TxPowerIndexMin")
    """The Transmit Power Index minimum value. Default: 0"""

    tx_power_index_max: Optional[int] = Field(default=UNSET, alias="TxPowerIndexMax")
    """The Transmit Power Index maximum value. Default: 15"""

    nb_trans_min: Optional[int] = Field(default=UNSET, alias="NbTransMin")
    """The minimum number of transmissions. Default: 0"""

    nb_trans_max: Optional[int] = Field(default=UNSET, alias="NbTransMax")
    """The maximum number of transmissions. Default: 3"""


class LoRaWanGetServiceProfileInfoDict(TypedDict):
    ul_rate: NotRequired[int]
    ul_bucket_size: NotRequired[int]
    ul_rate_policy: NotRequired[str]
    dl_rate: NotRequired[int]
    dl_bucket_size: NotRequired[int]
    dl_rate_policy: NotRequired[str]
    add_gw_metadata: NotRequired[bool]
    dev_status_req_freq: NotRequired[int]
    report_dev_status_battery: NotRequired[bool]
    report_dev_status_margin: NotRequired[bool]
    dr_min: NotRequired[int]
    dr_max: NotRequired[int]
    channel_mask: NotRequired[str]
    pr_allowed: NotRequired[bool]
    hr_allowed: NotRequired[bool]
    ra_allowed: NotRequired[bool]
    nwk_geo_loc: NotRequired[bool]
    target_per: NotRequired[int]
    min_gw_diversity: NotRequired[int]
    tx_power_index_min: NotRequired[int]
    tx_power_index_max: NotRequired[int]
    nb_trans_min: NotRequired[int]
    nb_trans_max: NotRequired[int]
