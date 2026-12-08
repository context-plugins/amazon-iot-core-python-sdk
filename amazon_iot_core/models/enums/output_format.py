from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormat(str, Enum):
    """Converts the command preprocessor result to the format defined by this parameter, before sending it to the
    device."""

    JSON = "JSON"
    CBOR = "CBOR"

    __str__ = str.__str__


OutputFormatOrStr: TypeAlias = Annotated[OutputFormat | str, open_enum_validator(OutputFormat)]
