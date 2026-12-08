from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .device_under_test import DeviceUnderTest, DeviceUnderTestDict
from .enums.protocol_suite_definition_information import ProtocolSuiteDefinitionInformationOrStr


class SuiteDefinitionInformation(SdkBaseModel):
    suite_definition_id: Optional[str] = Field(default=UNSET, alias="suiteDefinitionId")
    """Suite definition ID of the test suite."""

    suite_definition_name: Optional[str] = Field(default=UNSET, alias="suiteDefinitionName")
    """Suite name of the test suite."""

    default_devices: Optional[list[DeviceUnderTest]] = Field(default=UNSET, alias="defaultDevices")
    """Specifies the devices that are under test for the test suite."""

    intended_for_qualification: Optional[bool] = Field(default=UNSET, alias="intendedForQualification")
    """Specifies if the test suite is intended for qualification."""

    is_long_duration_test: Optional[bool] = Field(default=UNSET, alias="isLongDurationTest")
    """Verifies if the test suite is a long duration test."""

    protocol: Optional[ProtocolSuiteDefinitionInformationOrStr] = UNSET
    """Gets the MQTT protocol that is configured in the suite definition."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Date (in Unix epoch time) when the test suite was created."""


class SuiteDefinitionInformationDict(TypedDict):
    suite_definition_id: NotRequired[str]
    suite_definition_name: NotRequired[str]
    default_devices: NotRequired[list[DeviceUnderTestDict]]
    intended_for_qualification: NotRequired[bool]
    is_long_duration_test: NotRequired[bool]
    protocol: NotRequired[ProtocolSuiteDefinitionInformationOrStr]
    created_at: NotRequired[RFC3339DateTime]
