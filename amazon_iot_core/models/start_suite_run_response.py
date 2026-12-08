from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StartSuiteRunResponse(SdkBaseModel):
    suite_run_id: Optional[str] = Field(default=UNSET, alias="suiteRunId")
    """Suite Run ID of the started suite run."""

    suite_run_arn: Optional[str] = Field(default=UNSET, alias="suiteRunArn")
    """Amazon Resource Name (ARN) of the started suite run."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Starts a Device Advisor test suite run based on suite create time."""

    endpoint: Optional[str] = UNSET
    """The response of an Device Advisor test endpoint."""


class StartSuiteRunResponseDict(TypedDict):
    suite_run_id: NotRequired[str]
    suite_run_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    endpoint: NotRequired[str]
