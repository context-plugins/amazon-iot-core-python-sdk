from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator import ComparisonOperatorOrStr
from .machine_learning_detection_config import MachineLearningDetectionConfig, MachineLearningDetectionConfigDict
from .metric_value import MetricValue, MetricValueDict
from .statistical_threshold import StatisticalThreshold, StatisticalThresholdDict


class BehaviorCriteria(SdkBaseModel):
    comparison_operator: Optional[ComparisonOperatorOrStr] = Field(default=UNSET, alias="comparisonOperator")
    """The operator that relates the thing measured (metric) to the criteria (containing a value or
    statisticalThreshold). Valid operators include: string-list: in-set and not-in-set number-list: in-set and
    not-in-set ip-address-list: in-cidr-set and not-in-cidr-set number: less-than, less-than-equals, greater-than, and
    greater-than-equals"""

    value: Optional[MetricValue] = UNSET
    duration_seconds: Optional[int] = Field(default=UNSET, alias="durationSeconds")
    """Use this to specify the time duration over which the behavior is evaluated, for those criteria that have a time
    dimension (for example, NUM_MESSAGES_SENT). For a statisticalThreshhold metric comparison, measurements from all
    devices are accumulated over this time duration before being used to calculate percentiles, and later, measurements
    from an individual device are also accumulated over this time duration before being given a percentile rank. Cannot
    be used with list-based metric datatypes."""

    consecutive_datapoints_to_alarm: Optional[int] = Field(default=UNSET, alias="consecutiveDatapointsToAlarm")
    """If a device is in violation of the behavior for the specified number of consecutive datapoints, an alarm occurs.
    If not specified, the default is 1."""

    consecutive_datapoints_to_clear: Optional[int] = Field(default=UNSET, alias="consecutiveDatapointsToClear")
    """If an alarm has occurred and the offending device is no longer in violation of the behavior for the specified
    number of consecutive datapoints, the alarm is cleared. If not specified, the default is 1."""

    statistical_threshold: Optional[StatisticalThreshold] = Field(default=UNSET, alias="statisticalThreshold")
    ml_detection_config: Optional[MachineLearningDetectionConfig] = Field(default=UNSET, alias="mlDetectionConfig")


class BehaviorCriteriaDict(TypedDict):
    comparison_operator: NotRequired[ComparisonOperatorOrStr]
    value: NotRequired[MetricValueDict]
    duration_seconds: NotRequired[int]
    consecutive_datapoints_to_alarm: NotRequired[int]
    consecutive_datapoints_to_clear: NotRequired[int]
    statistical_threshold: NotRequired[StatisticalThresholdDict]
    ml_detection_config: NotRequired[MachineLearningDetectionConfigDict]
