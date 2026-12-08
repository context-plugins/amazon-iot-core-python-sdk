from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationPeriodSummaryMetricQuery(str, Enum):
    """The aggregation period of the summary metric."""

    ONE_HOUR = "OneHour"
    ONE_DAY = "OneDay"
    ONE_WEEK = "OneWeek"

    __str__ = str.__str__


AggregationPeriodSummaryMetricQueryOrStr: TypeAlias = Annotated[
    AggregationPeriodSummaryMetricQuery | str, open_enum_validator(AggregationPeriodSummaryMetricQuery)
]
