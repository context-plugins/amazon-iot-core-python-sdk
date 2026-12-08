from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_cacertificates_api import StatusAwsIoTCacertificatesApiOrStr


class CaCertificate(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The ARN of the CA certificate."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The ID of the CA certificate."""

    status: Optional[StatusAwsIoTCacertificatesApiOrStr] = UNSET
    """The status of the CA certificate. The status value REGISTER_INACTIVE is deprecated and should not be used."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the CA certificate was created."""


class CaCertificateDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    status: NotRequired[StatusAwsIoTCacertificatesApiOrStr]
    creation_date: NotRequired[RFC3339DateTime]
