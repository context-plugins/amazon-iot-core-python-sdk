from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_status_event_configuration import (
    ConnectionStatusEventConfiguration,
    ConnectionStatusEventConfigurationDict,
)
from .device_registration_state_event_configuration import (
    DeviceRegistrationStateEventConfiguration,
    DeviceRegistrationStateEventConfigurationDict,
)
from .join_event_configuration import JoinEventConfiguration, JoinEventConfigurationDict
from .message_delivery_status_event_configuration import (
    MessageDeliveryStatusEventConfiguration,
    MessageDeliveryStatusEventConfigurationDict,
)
from .proximity_event_configuration import ProximityEventConfiguration, ProximityEventConfigurationDict


class GetResourceEventConfigurationResponse(SdkBaseModel):
    device_registration_state: Optional[DeviceRegistrationStateEventConfiguration] = Field(
        default=UNSET, alias="DeviceRegistrationState"
    )
    proximity: Optional[ProximityEventConfiguration] = Field(default=UNSET, alias="Proximity")
    join: Optional[JoinEventConfiguration] = Field(default=UNSET, alias="Join")
    connection_status: Optional[ConnectionStatusEventConfiguration] = Field(default=UNSET, alias="ConnectionStatus")
    message_delivery_status: Optional[MessageDeliveryStatusEventConfiguration] = Field(
        default=UNSET, alias="MessageDeliveryStatus"
    )


class GetResourceEventConfigurationResponseDict(TypedDict):
    device_registration_state: NotRequired[DeviceRegistrationStateEventConfigurationDict]
    proximity: NotRequired[ProximityEventConfigurationDict]
    join: NotRequired[JoinEventConfigurationDict]
    connection_status: NotRequired[ConnectionStatusEventConfigurationDict]
    message_delivery_status: NotRequired[MessageDeliveryStatusEventConfigurationDict]
