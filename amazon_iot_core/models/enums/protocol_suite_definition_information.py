from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolSuiteDefinitionInformation(str, Enum):
    """Gets the MQTT protocol that is configured in the suite definition."""

    MQTT_V3_1_1 = "MqttV3_1_1"
    MQTT_V5 = "MqttV5"
    MQTT_V3_1_1_OVER_WEB_SOCKET = "MqttV3_1_1_OverWebSocket"
    MQTT_V5_OVER_WEB_SOCKET = "MqttV5_OverWebSocket"

    __str__ = str.__str__


ProtocolSuiteDefinitionInformationOrStr: TypeAlias = Annotated[
    ProtocolSuiteDefinitionInformation | str, open_enum_validator(ProtocolSuiteDefinitionInformation)
]
