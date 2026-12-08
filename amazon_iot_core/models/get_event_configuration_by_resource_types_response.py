from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_status_resource_type_event_configuration import (
    ConnectionStatusResourceTypeEventConfiguration,
    ConnectionStatusResourceTypeEventConfigurationDict,
)
from .device_registration_state_resource_type_event_configuration import (
    DeviceRegistrationStateResourceTypeEventConfiguration,
    DeviceRegistrationStateResourceTypeEventConfigurationDict,
)
from .join_resource_type_event_configuration import (
    JoinResourceTypeEventConfiguration,
    JoinResourceTypeEventConfigurationDict,
)
from .message_delivery_status_resource_type_event_configuration import (
    MessageDeliveryStatusResourceTypeEventConfiguration,
    MessageDeliveryStatusResourceTypeEventConfigurationDict,
)
from .proximity_resource_type_event_configuration import (
    ProximityResourceTypeEventConfiguration,
    ProximityResourceTypeEventConfigurationDict,
)


class GetEventConfigurationByResourceTypesResponse(SdkBaseModel):
    device_registration_state: Optional[DeviceRegistrationStateResourceTypeEventConfiguration] = Field(
        default=UNSET, alias="DeviceRegistrationState"
    )
    proximity: Optional[ProximityResourceTypeEventConfiguration] = Field(default=UNSET, alias="Proximity")
    join: Optional[JoinResourceTypeEventConfiguration] = Field(default=UNSET, alias="Join")
    connection_status: Optional[ConnectionStatusResourceTypeEventConfiguration] = Field(
        default=UNSET, alias="ConnectionStatus"
    )
    message_delivery_status: Optional[MessageDeliveryStatusResourceTypeEventConfiguration] = Field(
        default=UNSET, alias="MessageDeliveryStatus"
    )


class GetEventConfigurationByResourceTypesResponseDict(TypedDict):
    device_registration_state: NotRequired[DeviceRegistrationStateResourceTypeEventConfigurationDict]
    proximity: NotRequired[ProximityResourceTypeEventConfigurationDict]
    join: NotRequired[JoinResourceTypeEventConfigurationDict]
    connection_status: NotRequired[ConnectionStatusResourceTypeEventConfigurationDict]
    message_delivery_status: NotRequired[MessageDeliveryStatusResourceTypeEventConfigurationDict]
