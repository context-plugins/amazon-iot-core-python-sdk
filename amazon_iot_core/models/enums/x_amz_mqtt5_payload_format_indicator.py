from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzMqtt5PayloadFormatIndicator(str, Enum):
    UNSPECIFIED_BYTES = "UNSPECIFIED_BYTES"
    UTF8_DATA = "UTF8_DATA"

    __str__ = str.__str__


XAmzMqtt5PayloadFormatIndicatorOrStr: TypeAlias = Annotated[
    XAmzMqtt5PayloadFormatIndicator | str, open_enum_validator(XAmzMqtt5PayloadFormatIndicator)
]
