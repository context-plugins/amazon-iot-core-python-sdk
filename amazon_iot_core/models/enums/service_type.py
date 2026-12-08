from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceType(str, Enum):
    """The type of service delivered by the endpoint."""

    DATA = "DATA"
    CREDENTIAL_PROVIDER = "CREDENTIAL_PROVIDER"
    JOBS = "JOBS"

    __str__ = str.__str__


ServiceTypeOrStr: TypeAlias = Annotated[ServiceType | str, open_enum_validator(ServiceType)]
