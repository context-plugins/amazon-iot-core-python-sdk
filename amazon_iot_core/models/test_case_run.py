from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_suiteruns_api import StatusAwsIoTSuiterunsApiOrStr
from .test_case_scenario import TestCaseScenario, TestCaseScenarioDict


class TestCaseRun(SdkBaseModel):
    test_case_run_id: Optional[str] = Field(default=UNSET, alias="testCaseRunId")
    """Provides the test case run ID."""

    test_case_definition_id: Optional[str] = Field(default=UNSET, alias="testCaseDefinitionId")
    """Provides the test case run definition ID."""

    test_case_definition_name: Optional[str] = Field(default=UNSET, alias="testCaseDefinitionName")
    """Provides the test case run definition name."""

    status: Optional[StatusAwsIoTSuiterunsApiOrStr] = UNSET
    """Provides the test case run status. Status is one of the following: PASS: Test passed. FAIL: Test failed. PENDING:
    Test has not started running but is scheduled. RUNNING: Test is running. STOPPING: Test is performing cleanup steps.
    You will see this status only if you stop a suite run. STOPPED Test is stopped. You will see this status only if you
    stop a suite run. PASS_WITH_WARNINGS: Test passed with warnings. ERORR: Test faced an error when running due to an
    internal issue."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """Provides test case run start time."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """Provides test case run end time."""

    log_url: Optional[str] = Field(default=UNSET, alias="logUrl")
    """Provides test case run log URL."""

    warnings: Optional[str] = UNSET
    """Provides test case run warnings."""

    failure: Optional[str] = UNSET
    """Provides test case run failure result."""

    test_scenarios: Optional[list[TestCaseScenario]] = Field(default=UNSET, alias="testScenarios")
    """Provides the test scenarios for the test case run."""


class TestCaseRunDict(TypedDict):
    test_case_run_id: NotRequired[str]
    test_case_definition_id: NotRequired[str]
    test_case_definition_name: NotRequired[str]
    status: NotRequired[StatusAwsIoTSuiterunsApiOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    log_url: NotRequired[str]
    warnings: NotRequired[str]
    failure: NotRequired[str]
    test_scenarios: NotRequired[list[TestCaseScenarioDict]]
