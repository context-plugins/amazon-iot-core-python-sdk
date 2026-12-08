from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceUnderTest(SdkBaseModel):
    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """Lists device's thing ARN."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """Lists device's certificate ARN."""

    device_role_arn: Optional[str] = Field(default=UNSET, alias="deviceRoleArn")
    """Lists device's role ARN."""


class DeviceUnderTestDict(TypedDict):
    thing_arn: NotRequired[str]
    certificate_arn: NotRequired[str]
    device_role_arn: NotRequired[str]
