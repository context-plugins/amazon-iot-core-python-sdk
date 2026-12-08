from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplicationProtocol(str, Enum):
    """An enumerated string that speciﬁes the application-layer protocol. SECURE_MQTT - MQTT over TLS. MQTT_WSS - MQTT
    over WebSocket. HTTPS - HTTP over TLS. DEFAULT - Use a combination of port and Application Layer Protocol
    Negotiation (ALPN) to specify application_layer protocol. For more information, see Device communication
    protocols."""

    SECURE_MQTT = "SECURE_MQTT"
    MQTT_WSS = "MQTT_WSS"
    HTTPS = "HTTPS"
    DEFAULT = "DEFAULT"

    __str__ = str.__str__


ApplicationProtocolOrStr: TypeAlias = Annotated[ApplicationProtocol | str, open_enum_validator(ApplicationProtocol)]
