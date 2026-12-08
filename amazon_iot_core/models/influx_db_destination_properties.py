from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.influx_db_version import InfluxDbVersionOrStr
from .enums.secret_type import SecretTypeOrStr


class InfluxDbDestinationProperties(SdkBaseModel):
    endpoint: Optional[str] = UNSET
    """The URL of the InfluxDB instance that the destination writes to."""

    influx_db_version: Optional[InfluxDbVersionOrStr] = Field(default=UNSET, alias="influxDBVersion")
    """The major version of the InfluxDB instance. Valid values are V2 and V3."""

    secret_id: Optional[str] = Field(default=UNSET, alias="secretId")
    """The ARN or name of the Amazon Web Services Secrets Manager secret that contains the InfluxDB API token."""

    secret_type: Optional[SecretTypeOrStr] = Field(default=UNSET, alias="secretType")
    """The type of the secret that contains the InfluxDB API token. Valid values are SecretString and SecretBinary."""

    secret_key: Optional[str] = Field(default=UNSET, alias="secretKey")
    """The key that is read from the secret value when the secret contains a JSON object."""


class InfluxDbDestinationPropertiesDict(TypedDict):
    endpoint: NotRequired[str]
    influx_db_version: NotRequired[InfluxDbVersionOrStr]
    secret_id: NotRequired[str]
    secret_type: NotRequired[SecretTypeOrStr]
    secret_key: NotRequired[str]
