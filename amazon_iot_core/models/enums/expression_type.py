from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpressionType(str, Enum):
    """The type of value in Expression."""

    RULE_NAME = "RuleName"
    MQTT_TOPIC = "MqttTopic"

    __str__ = str.__str__


ExpressionTypeOrStr: TypeAlias = Annotated[ExpressionType | str, open_enum_validator(ExpressionType)]
