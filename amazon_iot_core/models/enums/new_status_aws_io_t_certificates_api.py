from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewStatusAwsIoTCertificatesApi(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    REVOKED = "REVOKED"
    PENDING_TRANSFER = "PENDING_TRANSFER"
    REGISTER_INACTIVE = "REGISTER_INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


NewStatusAwsIoTCertificatesApiOrStr: TypeAlias = Annotated[
    NewStatusAwsIoTCertificatesApi | str, open_enum_validator(NewStatusAwsIoTCertificatesApi)
]
