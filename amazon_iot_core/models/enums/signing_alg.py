from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SigningAlg(str, Enum):
    """The certificate chain algorithm provided by sidewalk."""

    ED25519 = "Ed25519"
    P256R1 = "P256r1"

    __str__ = str.__str__


SigningAlgOrStr: TypeAlias = Annotated[SigningAlg | str, open_enum_validator(SigningAlg)]
