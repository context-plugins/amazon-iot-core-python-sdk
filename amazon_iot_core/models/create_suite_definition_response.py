from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateSuiteDefinitionResponse(SdkBaseModel):
    suite_definition_id: Optional[str] = Field(default=UNSET, alias="suiteDefinitionId")
    """The UUID of the test suite created."""

    suite_definition_arn: Optional[str] = Field(default=UNSET, alias="suiteDefinitionArn")
    """The Amazon Resource Name (ARN) of the test suite."""

    suite_definition_name: Optional[str] = Field(default=UNSET, alias="suiteDefinitionName")
    """The suite definition name of the test suite. This is a required parameter."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the test suite was created."""


class CreateSuiteDefinitionResponseDict(TypedDict):
    suite_definition_id: NotRequired[str]
    suite_definition_arn: NotRequired[str]
    suite_definition_name: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
