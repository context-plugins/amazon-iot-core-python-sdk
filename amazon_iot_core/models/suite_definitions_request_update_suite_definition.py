from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .suite_definition_configuration import SuiteDefinitionConfiguration, SuiteDefinitionConfigurationDict


class SuiteDefinitionsRequestUpdateSuiteDefinition(SdkBaseModel):
    suite_definition_configuration: SuiteDefinitionConfiguration = Field(alias="suiteDefinitionConfiguration")


class SuiteDefinitionsRequestUpdateSuiteDefinitionDict(TypedDict):
    suite_definition_configuration: SuiteDefinitionConfigurationDict
