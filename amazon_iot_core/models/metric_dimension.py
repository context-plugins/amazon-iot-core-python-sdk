from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operator import OperatorOrStr


class MetricDimension(SdkBaseModel):
    dimension_name: str = Field(alias="dimensionName")
    """A unique identifier for the dimension."""

    operator: Optional[OperatorOrStr] = UNSET
    """Defines how the dimensionValues of a dimension are interpreted. For example, for dimension type TOPIC_FILTER, the
    IN operator, a message will be counted only if its topic matches one of the topic filters. With NOT_IN operator, a
    message will be counted only if it doesn't match any of the topic filters. The operator is optional: if it's not
    provided (is null), it will be interpreted as IN."""


class MetricDimensionDict(TypedDict):
    dimension_name: str
    operator: NotRequired[OperatorOrStr]
