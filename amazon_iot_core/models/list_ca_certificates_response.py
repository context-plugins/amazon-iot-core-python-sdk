from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ca_certificate import CaCertificate, CaCertificateDict


class ListCaCertificatesResponse(SdkBaseModel):
    certificates: Optional[list[CaCertificate]] = UNSET
    """The CA certificates registered in your Amazon Web Services account."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The current position within the list of CA certificates."""


class ListCaCertificatesResponseDict(TypedDict):
    certificates: NotRequired[list[CaCertificateDict]]
    next_marker: NotRequired[str]
