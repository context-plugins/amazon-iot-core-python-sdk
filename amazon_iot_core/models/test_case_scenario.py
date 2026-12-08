from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_test_case_scenario import StatusTestCaseScenarioOrStr
from .enums.test_case_scenario_type import TestCaseScenarioTypeOrStr


class TestCaseScenario(SdkBaseModel):
    test_case_scenario_id: Optional[str] = Field(default=UNSET, alias="testCaseScenarioId")
    """Provides test case scenario ID."""

    test_case_scenario_type: Optional[TestCaseScenarioTypeOrStr] = Field(default=UNSET, alias="testCaseScenarioType")
    """Provides test case scenario type. Type is one of the following: Advanced Basic"""

    status: Optional[StatusTestCaseScenarioOrStr] = UNSET
    """Provides the test case scenario status. Status is one of the following: PASS: Test passed. FAIL: Test failed.
    PENDING: Test has not started running but is scheduled. RUNNING: Test is running. STOPPING: Test is performing
    cleanup steps. You will see this status only if you stop a suite run. STOPPED Test is stopped. You will see this
    status only if you stop a suite run. PASS_WITH_WARNINGS: Test passed with warnings. ERORR: Test faced an error when
    running due to an internal issue."""

    failure: Optional[str] = UNSET
    """Provides test case scenario failure result."""

    system_message: Optional[str] = Field(default=UNSET, alias="systemMessage")
    """Provides test case scenario system messages if any."""


class TestCaseScenarioDict(TypedDict):
    test_case_scenario_id: NotRequired[str]
    test_case_scenario_type: NotRequired[TestCaseScenarioTypeOrStr]
    status: NotRequired[StatusTestCaseScenarioOrStr]
    failure: NotRequired[str]
    system_message: NotRequired[str]
