from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_check_configuration import AuditCheckConfiguration, AuditCheckConfigurationDict
from .audit_notification_target import AuditNotificationTarget, AuditNotificationTargetDict


class DescribeAccountAuditConfigurationResponse(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the role that grants permission to IoT to access information about your devices, policies,
    certificates, and other items as required when performing an audit. On the first call to
    UpdateAccountAuditConfiguration, this parameter is required."""

    audit_notification_target_configurations: Optional[dict[str, AuditNotificationTarget]] = Field(
        default=UNSET, alias="auditNotificationTargetConfigurations"
    )
    """Information about the targets to which audit notifications are sent for this account."""

    audit_check_configurations: Optional[dict[str, AuditCheckConfiguration]] = Field(
        default=UNSET, alias="auditCheckConfigurations"
    )
    """Which audit checks are enabled and disabled for this account."""


class DescribeAccountAuditConfigurationResponseDict(TypedDict):
    role_arn: NotRequired[str]
    audit_notification_target_configurations: NotRequired[dict[str, AuditNotificationTargetDict]]
    audit_check_configurations: NotRequired[dict[str, AuditCheckConfigurationDict]]
