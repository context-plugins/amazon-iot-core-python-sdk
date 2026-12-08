from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class OutgoingCertificate(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The certificate ARN."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The certificate ID."""

    transferred_to: Optional[str] = Field(default=UNSET, alias="transferredTo")
    """The Amazon Web Services account to which the transfer was made."""

    transfer_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="transferDate")
    """The date the transfer was initiated."""

    transfer_message: Optional[str] = Field(default=UNSET, alias="transferMessage")
    """The transfer message."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The certificate creation date."""


class OutgoingCertificateDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    transferred_to: NotRequired[str]
    transfer_date: NotRequired[RFC3339DateTime]
    transfer_message: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
