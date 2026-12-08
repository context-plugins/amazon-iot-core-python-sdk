from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageType(str, Enum):
    CUSTOM_COMMAND_ID_NOTIFY = "CUSTOM_COMMAND_ID_NOTIFY"
    CUSTOM_COMMAND_ID_GET = "CUSTOM_COMMAND_ID_GET"
    CUSTOM_COMMAND_ID_SET = "CUSTOM_COMMAND_ID_SET"
    CUSTOM_COMMAND_ID_RESP = "CUSTOM_COMMAND_ID_RESP"

    __str__ = str.__str__


MessageTypeOrStr: TypeAlias = Annotated[MessageType | str, open_enum_validator(MessageType)]
