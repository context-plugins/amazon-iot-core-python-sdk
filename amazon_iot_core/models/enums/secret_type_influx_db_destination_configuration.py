from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecretTypeInfluxDbDestinationConfiguration(str, Enum):
    """The type of the secret that contains the InfluxDB API token. Valid values are SecretString and SecretBinary. If
    omitted, IoT reads the secret as a string."""

    SECRET_STRING = "SecretString"
    SECRET_BINARY = "SecretBinary"

    __str__ = str.__str__


SecretTypeInfluxDbDestinationConfigurationOrStr: TypeAlias = Annotated[
    SecretTypeInfluxDbDestinationConfiguration | str, open_enum_validator(SecretTypeInfluxDbDestinationConfiguration)
]
