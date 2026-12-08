from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_suite_run_response import StatusGetSuiteRunResponseOrStr
from .suite_run_configuration import SuiteRunConfiguration, SuiteRunConfigurationDict
from .test_result import TestResult, TestResultDict


class GetSuiteRunResponse(SdkBaseModel):
    suite_definition_id: Optional[str] = Field(default=UNSET, alias="suiteDefinitionId")
    """Suite definition ID for the test suite run."""

    suite_definition_version: Optional[str] = Field(default=UNSET, alias="suiteDefinitionVersion")
    """Suite definition version for the test suite run."""

    suite_run_id: Optional[str] = Field(default=UNSET, alias="suiteRunId")
    """Suite run ID for the test suite run."""

    suite_run_arn: Optional[str] = Field(default=UNSET, alias="suiteRunArn")
    """The ARN of the suite run."""

    suite_run_configuration: Optional[SuiteRunConfiguration] = Field(default=UNSET, alias="suiteRunConfiguration")
    test_result: Optional[TestResult] = Field(default=UNSET, alias="testResult")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """Date (in Unix epoch time) when the test suite run started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """Date (in Unix epoch time) when the test suite run ended."""

    status: Optional[StatusGetSuiteRunResponseOrStr] = UNSET
    """Status for the test suite run."""

    error_reason: Optional[str] = Field(default=UNSET, alias="errorReason")
    """Error reason for any test suite run failure."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the suite run."""


class GetSuiteRunResponseDict(TypedDict):
    suite_definition_id: NotRequired[str]
    suite_definition_version: NotRequired[str]
    suite_run_id: NotRequired[str]
    suite_run_arn: NotRequired[str]
    suite_run_configuration: NotRequired[SuiteRunConfigurationDict]
    test_result: NotRequired[TestResultDict]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusGetSuiteRunResponseOrStr]
    error_reason: NotRequired[str]
    tags: NotRequired[dict[str, str]]
