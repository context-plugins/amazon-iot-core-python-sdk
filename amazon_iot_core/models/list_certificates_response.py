from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class ListCertificatesResponse(SdkBaseModel):
    certificates: Optional[list[Certificate]] = UNSET
    """The descriptions of the certificates."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """The marker for the next set of results, or null if there are no additional results."""


class ListCertificatesResponseDict(TypedDict):
    certificates: NotRequired[list[CertificateDict]]
    next_marker: NotRequired[str]
