from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .behavior import Behavior, BehaviorDict
from .enums.verification_state import VerificationStateOrStr
from .enums.violation_event_type import ViolationEventTypeOrStr
from .metric_value import MetricValue, MetricValueDict
from .violation_event_additional_info import ViolationEventAdditionalInfo, ViolationEventAdditionalInfoDict


class ViolationEvent(SdkBaseModel):
    violation_id: Optional[str] = Field(default=UNSET, alias="violationId")
    """The ID of the violation event."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing responsible for the violation event."""

    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    """The name of the security profile whose behavior was violated."""

    behavior: Optional[Behavior] = UNSET
    metric_value: Optional[MetricValue] = Field(default=UNSET, alias="metricValue")
    violation_event_additional_info: Optional[ViolationEventAdditionalInfo] = Field(
        default=UNSET, alias="violationEventAdditionalInfo"
    )
    violation_event_type: Optional[ViolationEventTypeOrStr] = Field(default=UNSET, alias="violationEventType")
    """The type of violation event."""

    verification_state: Optional[VerificationStateOrStr] = Field(default=UNSET, alias="verificationState")
    """The verification state of the violation (detect alarm)."""

    verification_state_description: Optional[str] = Field(default=UNSET, alias="verificationStateDescription")
    """The description of the verification state of the violation."""

    violation_event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="violationEventTime")
    """The time the violation event occurred."""


class ViolationEventDict(TypedDict):
    violation_id: NotRequired[str]
    thing_name: NotRequired[str]
    security_profile_name: NotRequired[str]
    behavior: NotRequired[BehaviorDict]
    metric_value: NotRequired[MetricValueDict]
    violation_event_additional_info: NotRequired[ViolationEventAdditionalInfoDict]
    violation_event_type: NotRequired[ViolationEventTypeOrStr]
    verification_state: NotRequired[VerificationStateOrStr]
    verification_state_description: NotRequired[str]
    violation_event_time: NotRequired[RFC3339DateTime]
