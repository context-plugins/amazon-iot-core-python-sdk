from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_provider_summary import CertificateProviderSummary, CertificateProviderSummaryDict


class ListCertificateProvidersResponse(SdkBaseModel):
    certificate_providers: Optional[list[CertificateProviderSummary]] = Field(
        default=UNSET, alias="certificateProviders"
    )
    """The list of certificate providers in your Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no more results."""


class ListCertificateProvidersResponseDict(TypedDict):
    certificate_providers: NotRequired[list[CertificateProviderSummaryDict]]
    next_token: NotRequired[str]
