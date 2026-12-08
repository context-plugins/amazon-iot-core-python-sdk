from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterCaCertificateResponse(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The CA certificate ARN."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The CA certificate identifier."""


class RegisterCaCertificateResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
