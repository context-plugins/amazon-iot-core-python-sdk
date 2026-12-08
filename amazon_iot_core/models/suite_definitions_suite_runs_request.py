from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suite_run_configuration import SuiteRunConfiguration, SuiteRunConfigurationDict


class SuiteDefinitionsSuiteRunsRequest(SdkBaseModel):
    suite_definition_version: Optional[str] = Field(default=UNSET, alias="suiteDefinitionVersion")
    """Suite definition version of the test suite."""

    suite_run_configuration: SuiteRunConfiguration = Field(alias="suiteRunConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """The tags to be attached to the suite run."""


class SuiteDefinitionsSuiteRunsRequestDict(TypedDict):
    suite_definition_version: NotRequired[str]
    suite_run_configuration: SuiteRunConfigurationDict
    tags: NotRequired[dict[str, str]]
