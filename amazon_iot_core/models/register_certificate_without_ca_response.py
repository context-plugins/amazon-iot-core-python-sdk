from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterCertificateWithoutCaResponse(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The Amazon Resource Name (ARN) of the registered certificate."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The ID of the registered certificate. (The last part of the certificate ARN contains the certificate ID."""


class RegisterCertificateWithoutCaResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
