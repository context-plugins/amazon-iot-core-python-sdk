from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class ListCertificatesByCaResponse(SdkBaseModel):
    certificates: Optional[list[Certificate]] = UNSET
    """The device certificates signed by the specified CA certificate."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The marker for the next set of results, or null if there are no additional results."""


class ListCertificatesByCaResponseDict(TypedDict):
    certificates: NotRequired[list[CertificateDict]]
    next_marker: NotRequired[str]
