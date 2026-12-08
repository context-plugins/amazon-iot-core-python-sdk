from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationPeriod(str, Enum):
    """The aggregation period of the metric."""

    ONE_HOUR = "OneHour"
    ONE_DAY = "OneDay"
    ONE_WEEK = "OneWeek"

    __str__ = str.__str__


AggregationPeriodOrStr: TypeAlias = Annotated[AggregationPeriod | str, open_enum_validator(AggregationPeriod)]
