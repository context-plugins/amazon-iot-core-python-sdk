from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_under_test import DeviceUnderTest, DeviceUnderTestDict
from .enums.protocol_aws_io_t_suitedefinitions_api import ProtocolAwsIoTSuitedefinitionsApiOrStr


class SuiteDefinitionConfiguration(SdkBaseModel):
    suite_definition_name: str = Field(alias="suiteDefinitionName")
    """Gets the suite definition name. This is a required parameter."""

    devices: Optional[list[DeviceUnderTest]] = UNSET
    """Gets the devices configured."""

    intended_for_qualification: Optional[bool] = Field(default=UNSET, alias="intendedForQualification")
    """Gets the tests intended for qualification in a suite."""

    is_long_duration_test: Optional[bool] = Field(default=UNSET, alias="isLongDurationTest")
    """Verifies if the test suite is a long duration test."""

    root_group: str = Field(alias="rootGroup")
    """Gets the test suite root group. This is a required parameter. For updating or creating the latest qualification
    suite, if intendedForQualification is set to true, rootGroup can be an empty string. If intendedForQualification is
    false, rootGroup cannot be an empty string. If rootGroup is empty, and intendedForQualification is set to true, all
    the qualification tests are included, and the configuration is default. For a qualification suite, the minimum
    length is 0, and the maximum is 2048. For a non-qualification suite, the minimum length is 1, and the maximum is
    2048."""

    device_permission_role_arn: str = Field(alias="devicePermissionRoleArn")
    """Gets the device permission ARN. This is a required parameter."""

    protocol: Optional[ProtocolAwsIoTSuitedefinitionsApiOrStr] = UNSET
    """Sets the MQTT protocol that is configured in the suite definition."""


class SuiteDefinitionConfigurationDict(TypedDict):
    suite_definition_name: str
    devices: NotRequired[list[DeviceUnderTestDict]]
    intended_for_qualification: NotRequired[bool]
    is_long_duration_test: NotRequired[bool]
    root_group: str
    device_permission_role_arn: str
    protocol: NotRequired[ProtocolAwsIoTSuitedefinitionsApiOrStr]
