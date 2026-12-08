from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationType(str, Enum):
    """An enumerated string that speciﬁes the authentication type. CUSTOM_AUTH_X509 - Use custom authentication and
    authorization with additional details from the X.509 client certificate. CUSTOM_AUTH - Use custom authentication and
    authorization. For more information, see Custom authentication and authorization. AWS_X509 - Use X.509 client
    certificates without custom authentication and authorization. For more information, see X.509 client certificates.
    AWS_SIGV4 - Use Amazon Web Services Signature Version 4. For more information, see IAM users, groups, and roles.
    DEFAULT - Use a combination of port"""

    CUSTOM_AUTH_X509 = "CUSTOM_AUTH_X509"
    CUSTOM_AUTH = "CUSTOM_AUTH"
    AWS_X509 = "AWS_X509"
    AWS_SIGV4 = "AWS_SIGV4"
    DEFAULT = "DEFAULT"

    __str__ = str.__str__


AuthenticationTypeOrStr: TypeAlias = Annotated[AuthenticationType | str, open_enum_validator(AuthenticationType)]
