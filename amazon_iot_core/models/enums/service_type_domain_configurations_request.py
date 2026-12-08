from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceTypeDomainConfigurationsRequest(str, Enum):
    """The type of service delivered by the endpoint. Amazon Web Services IoT Core currently supports only the DATA
    service type."""

    DATA = "DATA"
    CREDENTIAL_PROVIDER = "CREDENTIAL_PROVIDER"
    JOBS = "JOBS"

    __str__ = str.__str__


ServiceTypeDomainConfigurationsRequestOrStr: TypeAlias = Annotated[
    ServiceTypeDomainConfigurationsRequest | str, open_enum_validator(ServiceTypeDomainConfigurationsRequest)
]
