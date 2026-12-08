from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RejectCertificateTransferRequest(SdkBaseModel):
    reject_reason: Optional[str] = Field(default=UNSET, alias="rejectReason")
    """The reason the certificate transfer was rejected."""


class RejectCertificateTransferRequestDict(TypedDict):
    reject_reason: NotRequired[str]
