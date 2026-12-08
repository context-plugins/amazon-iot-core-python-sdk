from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateMode(str, Enum):
    """The mode of the CA. All the device certificates that are registered using this CA will be registered in the same
    mode as the CA. For more information about certificate mode for device certificates, see certificate mode."""

    DEFAULT = "DEFAULT"
    SNI_ONLY = "SNI_ONLY"

    __str__ = str.__str__


CertificateModeOrStr: TypeAlias = Annotated[CertificateMode | str, open_enum_validator(CertificateMode)]
