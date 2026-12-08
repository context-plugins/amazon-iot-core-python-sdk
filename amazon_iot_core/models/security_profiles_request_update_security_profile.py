from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alert_target import AlertTarget, AlertTargetDict
from .behavior import Behavior, BehaviorDict
from .metric_to_retain import MetricToRetain, MetricToRetainDict
from .metrics_export_config import MetricsExportConfig, MetricsExportConfigDict


class SecurityProfilesRequestUpdateSecurityProfile(SdkBaseModel):
    security_profile_description: Optional[str] = Field(default=UNSET, alias="securityProfileDescription")
    """A description of the security profile."""

    behaviors: Optional[list[Behavior]] = UNSET
    """Specifies the behaviors that, when violated by a device (thing), cause an alert."""

    alert_targets: Optional[dict[str, AlertTarget]] = Field(default=UNSET, alias="alertTargets")
    """Where the alerts are sent. (Alerts are always sent to the console.)"""

    additional_metrics_to_retain: Optional[list[str]] = Field(default=UNSET, alias="additionalMetricsToRetain")
    """Please use UpdateSecurityProfileRequest$additionalMetricsToRetainV2 instead. A list of metrics whose data is
    retained (stored). By default, data is retained for any metric used in the profile's behaviors, but it is also
    retained for any metric specified here. Can be used with custom metrics; cannot be used with dimensions."""

    additional_metrics_to_retain_v2: Optional[list[MetricToRetain]] = Field(
        default=UNSET, alias="additionalMetricsToRetainV2"
    )
    """A list of metrics whose data is retained (stored). By default, data is retained for any metric used in the
    profile's behaviors, but it is also retained for any metric specified here. Can be used with custom metrics; cannot
    be used with dimensions."""

    delete_behaviors: Optional[bool] = Field(default=UNSET, alias="deleteBehaviors")
    """If true, delete all behaviors defined for this security profile. If any behaviors are defined in the current
    invocation, an exception occurs."""

    delete_alert_targets: Optional[bool] = Field(default=UNSET, alias="deleteAlertTargets")
    """If true, delete all alertTargets defined for this security profile. If any alertTargets are defined in the
    current invocation, an exception occurs."""

    delete_additional_metrics_to_retain: Optional[bool] = Field(default=UNSET, alias="deleteAdditionalMetricsToRetain")
    """If true, delete all additionalMetricsToRetain defined for this security profile. If any additionalMetricsToRetain
    are defined in the current invocation, an exception occurs."""

    metrics_export_config: Optional[MetricsExportConfig] = Field(default=UNSET, alias="metricsExportConfig")
    delete_metrics_export_config: Optional[bool] = Field(default=UNSET, alias="deleteMetricsExportConfig")
    """Set the value as true to delete metrics export related configurations."""


class SecurityProfilesRequestUpdateSecurityProfileDict(TypedDict):
    security_profile_description: NotRequired[str]
    behaviors: NotRequired[list[BehaviorDict]]
    alert_targets: NotRequired[dict[str, AlertTargetDict]]
    additional_metrics_to_retain: NotRequired[list[str]]
    additional_metrics_to_retain_v2: NotRequired[list[MetricToRetainDict]]
    delete_behaviors: NotRequired[bool]
    delete_alert_targets: NotRequired[bool]
    delete_additional_metrics_to_retain: NotRequired[bool]
    metrics_export_config: NotRequired[MetricsExportConfigDict]
    delete_metrics_export_config: NotRequired[bool]
