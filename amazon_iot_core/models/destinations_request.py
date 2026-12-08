from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .topic_rule_destination_configuration import (
    TopicRuleDestinationConfiguration,
    TopicRuleDestinationConfigurationDict,
)


class DestinationsRequest(SdkBaseModel):
    destination_configuration: TopicRuleDestinationConfiguration = Field(alias="destinationConfiguration")


class DestinationsRequestDict(TypedDict):
    destination_configuration: TopicRuleDestinationConfigurationDict
