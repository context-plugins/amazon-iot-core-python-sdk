from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TransferData(SdkBaseModel):
    transfer_message: Optional[str] = Field(default=UNSET, alias="transferMessage")
    """The transfer message."""

    reject_reason: Optional[str] = Field(default=UNSET, alias="rejectReason")
    """The reason why the transfer was rejected."""

    transfer_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="transferDate")
    """The date the transfer took place."""

    accept_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="acceptDate")
    """The date the transfer was accepted."""

    reject_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="rejectDate")
    """The date the transfer was rejected."""


class TransferDataDict(TypedDict):
    transfer_message: NotRequired[str]
    reject_reason: NotRequired[str]
    transfer_date: NotRequired[RFC3339DateTime]
    accept_date: NotRequired[RFC3339DateTime]
    reject_date: NotRequired[RFC3339DateTime]
