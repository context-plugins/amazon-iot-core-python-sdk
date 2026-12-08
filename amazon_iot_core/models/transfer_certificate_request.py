from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransferCertificateRequest(SdkBaseModel):
    transfer_message: Optional[str] = Field(default=UNSET, alias="transferMessage")
    """The transfer message."""


class TransferCertificateRequestDict(TypedDict):
    transfer_message: NotRequired[str]
