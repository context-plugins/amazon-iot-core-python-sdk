from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationStatus(str, Enum):
    """The health status of KMS key and KMS access role. If either KMS key or KMS access role is UNHEALTHY, the return
    value will be UNHEALTHY. To use a customer managed KMS key, the value of configurationStatus must be HEALTHY."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


ConfigurationStatusOrStr: TypeAlias = Annotated[ConfigurationStatus | str, open_enum_validator(ConfigurationStatus)]
