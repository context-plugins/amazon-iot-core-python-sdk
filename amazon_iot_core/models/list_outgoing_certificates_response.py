from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outgoing_certificate import OutgoingCertificate, OutgoingCertificateDict


class ListOutgoingCertificatesResponse(SdkBaseModel):
    outgoing_certificates: Optional[list[OutgoingCertificate]] = Field(default=UNSET, alias="outgoingCertificates")
    """The certificates that are being transferred but not yet accepted."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The marker for the next set of results."""


class ListOutgoingCertificatesResponseDict(TypedDict):
    outgoing_certificates: NotRequired[list[OutgoingCertificateDict]]
    next_marker: NotRequired[str]
