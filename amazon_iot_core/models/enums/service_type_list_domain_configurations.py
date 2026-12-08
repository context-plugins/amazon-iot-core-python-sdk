from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceTypeListDomainConfigurations(str, Enum):
    DATA = "DATA"
    CREDENTIAL_PROVIDER = "CREDENTIAL_PROVIDER"
    JOBS = "JOBS"

    __str__ = str.__str__


ServiceTypeListDomainConfigurationsOrStr: TypeAlias = Annotated[
    ServiceTypeListDomainConfigurations | str, open_enum_validator(ServiceTypeListDomainConfigurations)
]
