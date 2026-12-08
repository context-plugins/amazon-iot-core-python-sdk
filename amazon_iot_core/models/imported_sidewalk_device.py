from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.onboarding_status import OnboardingStatusOrStr


class ImportedSidewalkDevice(SdkBaseModel):
    sidewalk_manufacturing_sn: Optional[str] = Field(default=UNSET, alias="SidewalkManufacturingSn")
    """The Sidewalk manufacturing serial number (SMSN) of the Sidewalk device."""

    onboarding_status: Optional[OnboardingStatusOrStr] = Field(default=UNSET, alias="OnboardingStatus")
    """The onboarding status of the Sidewalk device in the import task."""

    onboarding_status_reason: Optional[str] = Field(default=UNSET, alias="OnboardingStatusReason")
    """The reason for the onboarding status information for the Sidewalk device."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The time at which the status information was last updated."""


class ImportedSidewalkDeviceDict(TypedDict):
    sidewalk_manufacturing_sn: NotRequired[str]
    onboarding_status: NotRequired[OnboardingStatusOrStr]
    onboarding_status_reason: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
