from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.verification_state_aws_io_t_violations_api import VerificationStateAwsIoTViolationsApiOrStr


class ViolationsVerificationStateRequest(SdkBaseModel):
    verification_state: VerificationStateAwsIoTViolationsApiOrStr = Field(alias="verificationState")
    """The verification state of the violation."""

    verification_state_description: Optional[str] = Field(default=UNSET, alias="verificationStateDescription")
    """The description of the verification state of the violation (detect alarm)."""


class ViolationsVerificationStateRequestDict(TypedDict):
    verification_state: VerificationStateAwsIoTViolationsApiOrStr
    verification_state_description: NotRequired[str]
