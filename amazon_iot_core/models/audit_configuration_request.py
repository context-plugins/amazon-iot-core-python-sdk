from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_check_configuration import AuditCheckConfiguration, AuditCheckConfigurationDict
from .audit_notification_target import AuditNotificationTarget, AuditNotificationTargetDict


class AuditConfigurationRequest(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the role that grants permission to IoT to access information about your
    devices, policies, certificates, and other items as required when performing an audit."""

    audit_notification_target_configurations: Optional[dict[str, AuditNotificationTarget]] = Field(
        default=UNSET, alias="auditNotificationTargetConfigurations"
    )
    """Information about the targets to which audit notifications are sent."""

    audit_check_configurations: Optional[dict[str, AuditCheckConfiguration]] = Field(
        default=UNSET, alias="auditCheckConfigurations"
    )
    """Specifies which audit checks are enabled and disabled for this account. Use DescribeAccountAuditConfiguration to
    see the list of all checks, including those that are currently enabled. Some data collection might start immediately
    when certain checks are enabled. When a check is disabled, any data collected so far in relation to the check is
    deleted. You cannot disable a check if it's used by any scheduled audit. You must first delete the check from the
    scheduled audit or delete the scheduled audit itself. On the first call to UpdateAccountAuditConfiguration, this
    parameter is required and must"""


class AuditConfigurationRequestDict(TypedDict):
    role_arn: NotRequired[str]
    audit_notification_target_configurations: NotRequired[dict[str, AuditNotificationTargetDict]]
    audit_check_configurations: NotRequired[dict[str, AuditCheckConfigurationDict]]
