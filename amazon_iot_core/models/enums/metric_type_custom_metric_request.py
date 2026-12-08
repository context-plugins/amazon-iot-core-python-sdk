from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricTypeCustomMetricRequest(str, Enum):
    """The type of the custom metric. The type number only takes a single metric value as an input, but when you submit
    the metrics value in the DeviceMetrics report, you must pass it as an array with a single value."""

    STRING_LIST = "string-list"
    IP_ADDRESS_LIST = "ip-address-list"
    NUMBER_LIST = "number-list"
    NUMBER = "number"

    __str__ = str.__str__


MetricTypeCustomMetricRequestOrStr: TypeAlias = Annotated[
    MetricTypeCustomMetricRequest | str, open_enum_validator(MetricTypeCustomMetricRequest)
]
