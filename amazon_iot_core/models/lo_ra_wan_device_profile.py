from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanDeviceProfile(SdkBaseModel):
    supports_class_b: Optional[bool] = Field(default=UNSET, alias="SupportsClassB")
    """The SupportsClassB value."""

    class_b_timeout: Optional[int] = Field(default=UNSET, alias="ClassBTimeout")
    """The ClassBTimeout value."""

    ping_slot_period: Optional[int] = Field(default=UNSET, alias="PingSlotPeriod")
    """The PingSlotPeriod value."""

    ping_slot_dr: Optional[int] = Field(default=UNSET, alias="PingSlotDr")
    """The PingSlotDR value."""

    ping_slot_freq: Optional[int] = Field(default=UNSET, alias="PingSlotFreq")
    """The PingSlotFreq value."""

    supports_class_c: Optional[bool] = Field(default=UNSET, alias="SupportsClassC")
    """The SupportsClassC value."""

    class_c_timeout: Optional[int] = Field(default=UNSET, alias="ClassCTimeout")
    """The ClassCTimeout value."""

    mac_version: Optional[str] = Field(default=UNSET, alias="MacVersion")
    """The MAC version (such as OTAA 1.1 or OTAA 1.0.3) to use with this device profile."""

    reg_params_revision: Optional[str] = Field(default=UNSET, alias="RegParamsRevision")
    """The version of regional parameters."""

    rx_delay1: Optional[int] = Field(default=UNSET, alias="RxDelay1")
    """The RXDelay1 value."""

    rx_dr_offset1: Optional[int] = Field(default=UNSET, alias="RxDrOffset1")
    """The RXDROffset1 value."""

    rx_data_rate2: Optional[int] = Field(default=UNSET, alias="RxDataRate2")
    """The RXDataRate2 value."""

    rx_freq2: Optional[int] = Field(default=UNSET, alias="RxFreq2")
    """The RXFreq2 value."""

    factory_preset_freqs_list: Optional[list[int]] = Field(default=UNSET, alias="FactoryPresetFreqsList")
    """The list of values that make up the FactoryPresetFreqs value."""

    max_eirp: Optional[int] = Field(default=UNSET, alias="MaxEirp")
    """The MaxEIRP value."""

    max_duty_cycle: Optional[int] = Field(default=UNSET, alias="MaxDutyCycle")
    """The MaxDutyCycle value. It ranges from 0 to 15."""

    rf_region: Optional[str] = Field(default=UNSET, alias="RfRegion")
    """The frequency band (RFRegion) value."""

    supports_join: Optional[bool] = Field(default=UNSET, alias="SupportsJoin")
    """The SupportsJoin value."""

    supports32_bit_f_cnt: Optional[bool] = Field(default=UNSET, alias="Supports32BitFCnt")
    """The Supports32BitFCnt value."""


class LoRaWanDeviceProfileDict(TypedDict):
    supports_class_b: NotRequired[bool]
    class_b_timeout: NotRequired[int]
    ping_slot_period: NotRequired[int]
    ping_slot_dr: NotRequired[int]
    ping_slot_freq: NotRequired[int]
    supports_class_c: NotRequired[bool]
    class_c_timeout: NotRequired[int]
    mac_version: NotRequired[str]
    reg_params_revision: NotRequired[str]
    rx_delay1: NotRequired[int]
    rx_dr_offset1: NotRequired[int]
    rx_data_rate2: NotRequired[int]
    rx_freq2: NotRequired[int]
    factory_preset_freqs_list: NotRequired[list[int]]
    max_eirp: NotRequired[int]
    max_duty_cycle: NotRequired[int]
    rf_region: NotRequired[str]
    supports_join: NotRequired[bool]
    supports32_bit_f_cnt: NotRequired[bool]
