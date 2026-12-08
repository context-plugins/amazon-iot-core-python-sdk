from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameSummaryMetricQuery(str, Enum):
    """The name of the metric."""

    DEVICE_RSSI = "DeviceRSSI"
    DEVICE_SNR = "DeviceSNR"
    DEVICE_ROAMING_RSSI = "DeviceRoamingRSSI"
    DEVICE_ROAMING_SNR = "DeviceRoamingSNR"
    DEVICE_UPLINK_COUNT = "DeviceUplinkCount"
    DEVICE_DOWNLINK_COUNT = "DeviceDownlinkCount"
    DEVICE_UPLINK_LOST_COUNT = "DeviceUplinkLostCount"
    DEVICE_UPLINK_LOST_RATE = "DeviceUplinkLostRate"
    DEVICE_JOIN_REQUEST_COUNT = "DeviceJoinRequestCount"
    DEVICE_JOIN_ACCEPT_COUNT = "DeviceJoinAcceptCount"
    DEVICE_ROAMING_UPLINK_COUNT = "DeviceRoamingUplinkCount"
    DEVICE_ROAMING_DOWNLINK_COUNT = "DeviceRoamingDownlinkCount"
    GATEWAY_UP_TIME = "GatewayUpTime"
    GATEWAY_DOWN_TIME = "GatewayDownTime"
    GATEWAY_RSSI = "GatewayRSSI"
    GATEWAY_SNR = "GatewaySNR"
    GATEWAY_UPLINK_COUNT = "GatewayUplinkCount"
    GATEWAY_DOWNLINK_COUNT = "GatewayDownlinkCount"
    GATEWAY_JOIN_REQUEST_COUNT = "GatewayJoinRequestCount"
    GATEWAY_JOIN_ACCEPT_COUNT = "GatewayJoinAcceptCount"
    AWS_ACCOUNT_UPLINK_COUNT = "AwsAccountUplinkCount"
    AWS_ACCOUNT_DOWNLINK_COUNT = "AwsAccountDownlinkCount"
    AWS_ACCOUNT_UPLINK_LOST_COUNT = "AwsAccountUplinkLostCount"
    AWS_ACCOUNT_UPLINK_LOST_RATE = "AwsAccountUplinkLostRate"
    AWS_ACCOUNT_JOIN_REQUEST_COUNT = "AwsAccountJoinRequestCount"
    AWS_ACCOUNT_JOIN_ACCEPT_COUNT = "AwsAccountJoinAcceptCount"
    AWS_ACCOUNT_ROAMING_UPLINK_COUNT = "AwsAccountRoamingUplinkCount"
    AWS_ACCOUNT_ROAMING_DOWNLINK_COUNT = "AwsAccountRoamingDownlinkCount"
    AWS_ACCOUNT_DEVICE_COUNT = "AwsAccountDeviceCount"
    AWS_ACCOUNT_GATEWAY_COUNT = "AwsAccountGatewayCount"
    AWS_ACCOUNT_ACTIVE_DEVICE_COUNT = "AwsAccountActiveDeviceCount"
    AWS_ACCOUNT_ACTIVE_GATEWAY_COUNT = "AwsAccountActiveGatewayCount"

    __str__ = str.__str__


MetricNameSummaryMetricQueryOrStr: TypeAlias = Annotated[
    MetricNameSummaryMetricQuery | str, open_enum_validator(MetricNameSummaryMetricQuery)
]
