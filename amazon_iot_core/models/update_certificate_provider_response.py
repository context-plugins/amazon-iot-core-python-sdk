from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateCertificateProviderResponse(SdkBaseModel):
    certificate_provider_name: Optional[str] = Field(default=UNSET, alias="certificateProviderName")
    """The name of the certificate provider."""

    certificate_provider_arn: Optional[str] = Field(default=UNSET, alias="certificateProviderArn")
    """The ARN of the certificate provider."""


class UpdateCertificateProviderResponseDict(TypedDict):
    certificate_provider_name: NotRequired[str]
    certificate_provider_arn: NotRequired[str]
