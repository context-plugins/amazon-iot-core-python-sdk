from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionType(str, Enum):
    """The type of mitigation action."""

    UPDATE_DEVICE_CERTIFICATE = "UPDATE_DEVICE_CERTIFICATE"
    UPDATE_CA_CERTIFICATE = "UPDATE_CA_CERTIFICATE"
    ADD_THINGS_TO_THING_GROUP = "ADD_THINGS_TO_THING_GROUP"
    REPLACE_DEFAULT_POLICY_VERSION = "REPLACE_DEFAULT_POLICY_VERSION"
    ENABLE_IOT_LOGGING = "ENABLE_IOT_LOGGING"
    PUBLISH_FINDING_TO_SNS = "PUBLISH_FINDING_TO_SNS"

    __str__ = str.__str__


ActionTypeOrStr: TypeAlias = Annotated[ActionType | str, open_enum_validator(ActionType)]
