from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainConfigurationStatusDomainConfigurationsRequest(str, Enum):
    """The status to which the domain configuration should be updated."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DomainConfigurationStatusDomainConfigurationsRequestOrStr: TypeAlias = Annotated[
    DomainConfigurationStatusDomainConfigurationsRequest | str,
    open_enum_validator(DomainConfigurationStatusDomainConfigurationsRequest),
]
