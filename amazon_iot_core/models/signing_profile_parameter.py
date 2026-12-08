from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SigningProfileParameter(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """Certificate ARN."""

    platform: Optional[str] = UNSET
    """The hardware platform of your device."""

    certificate_path_on_device: Optional[str] = Field(default=UNSET, alias="certificatePathOnDevice")
    """The location of the code-signing certificate on your device."""


class SigningProfileParameterDict(TypedDict):
    certificate_arn: NotRequired[str]
    platform: NotRequired[str]
    certificate_path_on_device: NotRequired[str]
