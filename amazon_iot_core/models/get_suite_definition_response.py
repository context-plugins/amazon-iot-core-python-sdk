from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .suite_definition_configuration import SuiteDefinitionConfiguration, SuiteDefinitionConfigurationDict


class GetSuiteDefinitionResponse(SdkBaseModel):
    suite_definition_id: Optional[str] = Field(default=UNSET, alias="suiteDefinitionId")
    """Suite definition ID of the suite definition."""

    suite_definition_arn: Optional[str] = Field(default=UNSET, alias="suiteDefinitionArn")
    """The ARN of the suite definition."""

    suite_definition_version: Optional[str] = Field(default=UNSET, alias="suiteDefinitionVersion")
    """Suite definition version of the suite definition."""

    latest_version: Optional[str] = Field(default=UNSET, alias="latestVersion")
    """Latest suite definition version of the suite definition."""

    suite_definition_configuration: Optional[SuiteDefinitionConfiguration] = Field(
        default=UNSET, alias="suiteDefinitionConfiguration"
    )
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Date (in Unix epoch time) when the suite definition was created."""

    last_modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedAt")
    """Date (in Unix epoch time) when the suite definition was last modified."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the suite definition."""


class GetSuiteDefinitionResponseDict(TypedDict):
    suite_definition_id: NotRequired[str]
    suite_definition_arn: NotRequired[str]
    suite_definition_version: NotRequired[str]
    latest_version: NotRequired[str]
    suite_definition_configuration: NotRequired[SuiteDefinitionConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    last_modified_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
