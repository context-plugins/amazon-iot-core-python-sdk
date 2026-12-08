from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_suite_run_information import StatusSuiteRunInformationOrStr


class SuiteRunInformation(SdkBaseModel):
    suite_definition_id: Optional[str] = Field(default=UNSET, alias="suiteDefinitionId")
    """Suite definition ID of the suite run."""

    suite_definition_version: Optional[str] = Field(default=UNSET, alias="suiteDefinitionVersion")
    """Suite definition version of the suite run."""

    suite_definition_name: Optional[str] = Field(default=UNSET, alias="suiteDefinitionName")
    """Suite definition name of the suite run."""

    suite_run_id: Optional[str] = Field(default=UNSET, alias="suiteRunId")
    """Suite run ID of the suite run."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Date (in Unix epoch time) when the suite run was created."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """Date (in Unix epoch time) when the suite run was started."""

    end_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endAt")
    """Date (in Unix epoch time) when the suite run ended."""

    status: Optional[StatusSuiteRunInformationOrStr] = UNSET
    """Status of the suite run."""

    passed: Optional[int] = UNSET
    """Number of test cases that passed in the suite run."""

    failed: Optional[int] = UNSET
    """Number of test cases that failed in the suite run."""


class SuiteRunInformationDict(TypedDict):
    suite_definition_id: NotRequired[str]
    suite_definition_version: NotRequired[str]
    suite_definition_name: NotRequired[str]
    suite_run_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    end_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusSuiteRunInformationOrStr]
    passed: NotRequired[int]
    failed: NotRequired[int]
