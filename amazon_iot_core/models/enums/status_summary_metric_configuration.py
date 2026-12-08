from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSummaryMetricConfiguration(str, Enum):
    """The status of the configuration of summary metrics."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


StatusSummaryMetricConfigurationOrStr: TypeAlias = Annotated[
    StatusSummaryMetricConfiguration | str, open_enum_validator(StatusSummaryMetricConfiguration)
]
