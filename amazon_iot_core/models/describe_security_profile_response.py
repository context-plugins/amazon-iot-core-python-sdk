from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .alert_target import AlertTarget, AlertTargetDict
from .behavior import Behavior, BehaviorDict
from .metric_to_retain import MetricToRetain, MetricToRetainDict
from .metrics_export_config import MetricsExportConfig, MetricsExportConfigDict


class DescribeSecurityProfileResponse(SdkBaseModel):
    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    """The name of the security profile."""

    security_profile_arn: Optional[str] = Field(default=UNSET, alias="securityProfileArn")
    """The ARN of the security profile."""

    security_profile_description: Optional[str] = Field(default=UNSET, alias="securityProfileDescription")
    """A description of the security profile (associated with the security profile when it was created or updated)."""

    behaviors: Optional[list[Behavior]] = UNSET
    """Specifies the behaviors that, when violated by a device (thing), cause an alert."""

    alert_targets: Optional[dict[str, AlertTarget]] = Field(default=UNSET, alias="alertTargets")
    """Where the alerts are sent. (Alerts are always sent to the console.)"""

    additional_metrics_to_retain: Optional[list[str]] = Field(default=UNSET, alias="additionalMetricsToRetain")
    """Please use DescribeSecurityProfileResponse$additionalMetricsToRetainV2 instead. A list of metrics whose data is
    retained (stored). By default, data is retained for any metric used in the profile's behaviors, but it is also
    retained for any metric specified here."""

    additional_metrics_to_retain_v2: Optional[list[MetricToRetain]] = Field(
        default=UNSET, alias="additionalMetricsToRetainV2"
    )
    """A list of metrics whose data is retained (stored). By default, data is retained for any metric used in the
    profile's behaviors, but it is also retained for any metric specified here."""

    version: Optional[int] = UNSET
    """The version of the security profile. A new version is generated whenever the security profile is updated."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The time the security profile was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The time the security profile was last modified."""

    metrics_export_config: Optional[MetricsExportConfig] = Field(default=UNSET, alias="metricsExportConfig")


class DescribeSecurityProfileResponseDict(TypedDict):
    security_profile_name: NotRequired[str]
    security_profile_arn: NotRequired[str]
    security_profile_description: NotRequired[str]
    behaviors: NotRequired[list[BehaviorDict]]
    alert_targets: NotRequired[dict[str, AlertTargetDict]]
    additional_metrics_to_retain: NotRequired[list[str]]
    additional_metrics_to_retain_v2: NotRequired[list[MetricToRetainDict]]
    version: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    metrics_export_config: NotRequired[MetricsExportConfigDict]
