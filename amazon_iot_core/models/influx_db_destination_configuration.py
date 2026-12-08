from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.influx_db_version import InfluxDbVersionOrStr
from .enums.secret_type_influx_db_destination_configuration import SecretTypeInfluxDbDestinationConfigurationOrStr


class InfluxDbDestinationConfiguration(SdkBaseModel):
    endpoint: str
    """The URL of the InfluxDB instance to write to."""

    influx_db_version: InfluxDbVersionOrStr = Field(alias="influxDBVersion")
    """The major version of the InfluxDB instance. Valid values are V2 and V3."""

    secret_id: str = Field(alias="secretId")
    """The ARN or name of the Amazon Web Services Secrets Manager secret that contains the InfluxDB API token."""

    secret_type: Optional[SecretTypeInfluxDbDestinationConfigurationOrStr] = Field(default=UNSET, alias="secretType")
    """The type of the secret that contains the InfluxDB API token. Valid values are SecretString and SecretBinary. If
    omitted, IoT reads the secret as a string."""

    secret_key: Optional[str] = Field(default=UNSET, alias="secretKey")
    """The key to read from the secret value when the secret contains a JSON object. If omitted, IoT uses the entire
    secret value as the InfluxDB API token."""


class InfluxDbDestinationConfigurationDict(TypedDict):
    endpoint: str
    influx_db_version: InfluxDbVersionOrStr
    secret_id: str
    secret_type: NotRequired[SecretTypeInfluxDbDestinationConfigurationOrStr]
    secret_key: NotRequired[str]
