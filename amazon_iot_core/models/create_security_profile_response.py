from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSecurityProfileResponse(SdkBaseModel):
    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    """The name you gave to the security profile."""

    security_profile_arn: Optional[str] = Field(default=UNSET, alias="securityProfileArn")
    """The ARN of the security profile."""


class CreateSecurityProfileResponseDict(TypedDict):
    security_profile_name: NotRequired[str]
    security_profile_arn: NotRequired[str]
