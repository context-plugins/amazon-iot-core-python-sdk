from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.server_certificate_status import ServerCertificateStatusOrStr


class ServerCertificateSummary(SdkBaseModel):
    server_certificate_arn: Optional[str] = Field(default=UNSET, alias="serverCertificateArn")
    """The ARN of the server certificate."""

    server_certificate_status: Optional[ServerCertificateStatusOrStr] = Field(
        default=UNSET, alias="serverCertificateStatus"
    )
    """The status of the server certificate."""

    server_certificate_status_detail: Optional[str] = Field(default=UNSET, alias="serverCertificateStatusDetail")
    """Details that explain the status of the server certificate."""


class ServerCertificateSummaryDict(TypedDict):
    server_certificate_arn: NotRequired[str]
    server_certificate_status: NotRequired[ServerCertificateStatusOrStr]
    server_certificate_status_detail: NotRequired[str]
