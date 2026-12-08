from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_url_destination_configuration import HttpUrlDestinationConfiguration, HttpUrlDestinationConfigurationDict
from .influx_db_destination_configuration import InfluxDbDestinationConfiguration, InfluxDbDestinationConfigurationDict
from .vpc_destination_configuration import VpcDestinationConfiguration, VpcDestinationConfigurationDict


class TopicRuleDestinationConfiguration(SdkBaseModel):
    http_url_configuration: Optional[HttpUrlDestinationConfiguration] = Field(
        default=UNSET, alias="httpUrlConfiguration"
    )
    vpc_configuration: Optional[VpcDestinationConfiguration] = Field(default=UNSET, alias="vpcConfiguration")
    influx_db_configuration: Optional[InfluxDbDestinationConfiguration] = Field(
        default=UNSET, alias="influxDBConfiguration"
    )


class TopicRuleDestinationConfigurationDict(TypedDict):
    http_url_configuration: NotRequired[HttpUrlDestinationConfigurationDict]
    vpc_configuration: NotRequired[VpcDestinationConfigurationDict]
    influx_db_configuration: NotRequired[InfluxDbDestinationConfigurationDict]
