from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suite_definition_configuration import SuiteDefinitionConfiguration, SuiteDefinitionConfigurationDict


class SuiteDefinitionsRequest(SdkBaseModel):
    suite_definition_configuration: SuiteDefinitionConfiguration = Field(alias="suiteDefinitionConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """The tags to be attached to the suite definition."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token for the test suite definition creation. This token is used for tracking test suite definition
    creation using retries and obtaining its status. This parameter is optional."""


class SuiteDefinitionsRequestDict(TypedDict):
    suite_definition_configuration: SuiteDefinitionConfigurationDict
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
