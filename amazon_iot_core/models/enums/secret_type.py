from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecretType(str, Enum):
    """The type of the secret that contains the InfluxDB API token. Valid values are SecretString and SecretBinary."""

    SECRET_STRING = "SecretString"
    SECRET_BINARY = "SecretBinary"

    __str__ = str.__str__


SecretTypeOrStr: TypeAlias = Annotated[SecretType | str, open_enum_validator(SecretType)]
