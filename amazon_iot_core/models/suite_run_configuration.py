from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_under_test import DeviceUnderTest, DeviceUnderTestDict


class SuiteRunConfiguration(SdkBaseModel):
    primary_device: DeviceUnderTest = Field(alias="primaryDevice")
    selected_test_list: Optional[list[str]] = Field(default=UNSET, alias="selectedTestList")
    """Sets test case list."""

    parallel_run: Optional[bool] = Field(default=UNSET, alias="parallelRun")
    """TRUE if multiple test suites run in parallel."""


class SuiteRunConfigurationDict(TypedDict):
    primary_device: DeviceUnderTestDict
    selected_test_list: NotRequired[list[str]]
    parallel_run: NotRequired[bool]
