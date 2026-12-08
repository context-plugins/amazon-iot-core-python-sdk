from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeAwsIoTTestAuthorizationApi(str, Enum):
    """The type of action for which the principal is being authorized."""

    PUBLISH = "PUBLISH"
    SUBSCRIBE = "SUBSCRIBE"
    RECEIVE = "RECEIVE"
    CONNECT = "CONNECT"

    __str__ = str.__str__


ActionTypeAwsIoTTestAuthorizationApiOrStr: TypeAlias = Annotated[
    ActionTypeAwsIoTTestAuthorizationApi | str, open_enum_validator(ActionTypeAwsIoTTestAuthorizationApi)
]
