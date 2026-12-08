from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .behavior import Behavior, BehaviorDict
from .enums.verification_state import VerificationStateOrStr
from .metric_value import MetricValue, MetricValueDict
from .violation_event_additional_info import ViolationEventAdditionalInfo, ViolationEventAdditionalInfoDict


class ActiveViolation(SdkBaseModel):
    violation_id: Optional[str] = Field(default=UNSET, alias="violationId")
    """The ID of the active violation."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing responsible for the active violation."""

    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    """The security profile with the behavior is in violation."""

    behavior: Optional[Behavior] = UNSET
    last_violation_value: Optional[MetricValue] = Field(default=UNSET, alias="lastViolationValue")
    violation_event_additional_info: Optional[ViolationEventAdditionalInfo] = Field(
        default=UNSET, alias="violationEventAdditionalInfo"
    )
    verification_state: Optional[VerificationStateOrStr] = Field(default=UNSET, alias="verificationState")
    """The verification state of the violation (detect alarm)."""

    verification_state_description: Optional[str] = Field(default=UNSET, alias="verificationStateDescription")
    """The description of the verification state of the violation."""

    last_violation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastViolationTime")
    """The time the most recent violation occurred."""

    violation_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="violationStartTime")
    """The time the violation started."""


class ActiveViolationDict(TypedDict):
    violation_id: NotRequired[str]
    thing_name: NotRequired[str]
    security_profile_name: NotRequired[str]
    behavior: NotRequired[BehaviorDict]
    last_violation_value: NotRequired[MetricValueDict]
    violation_event_additional_info: NotRequired[ViolationEventAdditionalInfoDict]
    verification_state: NotRequired[VerificationStateOrStr]
    verification_state_description: NotRequired[str]
    last_violation_time: NotRequired[RFC3339DateTime]
    violation_start_time: NotRequired[RFC3339DateTime]
