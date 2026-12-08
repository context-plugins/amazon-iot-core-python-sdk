from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountDefaultForOperation(str, Enum):
    CREATE_CERTIFICATE_FROM_CSR = "CreateCertificateFromCsr"

    __str__ = str.__str__


AccountDefaultForOperationOrStr: TypeAlias = Annotated[
    AccountDefaultForOperation | str, open_enum_validator(AccountDefaultForOperation)
]
