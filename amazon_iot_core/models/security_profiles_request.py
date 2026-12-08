from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alert_target import AlertTarget, AlertTargetDict
from .behavior import Behavior, BehaviorDict
from .metric_to_retain import MetricToRetain, MetricToRetainDict
from .metrics_export_config import MetricsExportConfig, MetricsExportConfigDict
from .tag_model import TagModel, TagModelDict


class SecurityProfilesRequest(SdkBaseModel):
    security_profile_description: Optional[str] = Field(default=UNSET, alias="securityProfileDescription")
    """A description of the security profile."""

    behaviors: Optional[list[Behavior]] = UNSET
    """Specifies the behaviors that, when violated by a device (thing), cause an alert."""

    alert_targets: Optional[dict[str, AlertTarget]] = Field(default=UNSET, alias="alertTargets")
    """Specifies the destinations to which alerts are sent. (Alerts are always sent to the console.) Alerts are
    generated when a device (thing) violates a behavior."""

    additional_metrics_to_retain: Optional[list[str]] = Field(default=UNSET, alias="additionalMetricsToRetain")
    """Please use CreateSecurityProfileRequest$additionalMetricsToRetainV2 instead. A list of metrics whose data is
    retained (stored). By default, data is retained for any metric used in the profile's behaviors, but it is also
    retained for any metric specified here. Can be used with custom metrics; cannot be used with dimensions."""

    additional_metrics_to_retain_v2: Optional[list[MetricToRetain]] = Field(
        default=UNSET, alias="additionalMetricsToRetainV2"
    )
    """A list of metrics whose data is retained (stored). By default, data is retained for any metric used in the
    profile's behaviors, but it is also retained for any metric specified here. Can be used with custom metrics; cannot
    be used with dimensions."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the security profile."""

    metrics_export_config: Optional[MetricsExportConfig] = Field(default=UNSET, alias="metricsExportConfig")


class SecurityProfilesRequestDict(TypedDict):
    security_profile_description: NotRequired[str]
    behaviors: NotRequired[list[BehaviorDict]]
    alert_targets: NotRequired[dict[str, AlertTargetDict]]
    additional_metrics_to_retain: NotRequired[list[str]]
    additional_metrics_to_retain_v2: NotRequired[list[MetricToRetainDict]]
    tags: NotRequired[list[TagModelDict]]
    metrics_export_config: NotRequired[MetricsExportConfigDict]
