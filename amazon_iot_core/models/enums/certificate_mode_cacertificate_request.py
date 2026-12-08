from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateModeCacertificateRequest(str, Enum):
    """Describes the certificate mode in which the Certificate Authority (CA) will be registered. If the
    verificationCertificate field is not provided, set certificateMode to be SNI_ONLY. If the verificationCertificate
    field is provided, set certificateMode to be DEFAULT. When certificateMode is not provided, it defaults to DEFAULT.
    All the device certificates that are registered using this CA will be registered in the same certificate mode as the
    CA. For more information about certificate mode for device certificates, see certificate mode."""

    DEFAULT = "DEFAULT"
    SNI_ONLY = "SNI_ONLY"

    __str__ = str.__str__


CertificateModeCacertificateRequestOrStr: TypeAlias = Annotated[
    CertificateModeCacertificateRequest | str, open_enum_validator(CertificateModeCacertificateRequest)
]
