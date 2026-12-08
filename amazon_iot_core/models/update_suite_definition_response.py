from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UpdateSuiteDefinitionResponse(SdkBaseModel):
    suite_definition_id: Optional[str] = Field(default=UNSET, alias="suiteDefinitionId")
    """Suite definition ID of the updated test suite."""

    suite_definition_arn: Optional[str] = Field(default=UNSET, alias="suiteDefinitionArn")
    """Amazon Resource Name (ARN) of the updated test suite."""

    suite_definition_name: Optional[str] = Field(default=UNSET, alias="suiteDefinitionName")
    """Updates the suite definition name. This is a required parameter."""

    suite_definition_version: Optional[str] = Field(default=UNSET, alias="suiteDefinitionVersion")
    """Suite definition version of the updated test suite."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Timestamp of when the test suite was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """Timestamp of when the test suite was updated."""


class UpdateSuiteDefinitionResponseDict(TypedDict):
    suite_definition_id: NotRequired[str]
    suite_definition_arn: NotRequired[str]
    suite_definition_name: NotRequired[str]
    suite_definition_version: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
