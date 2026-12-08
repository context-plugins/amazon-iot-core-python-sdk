from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tunnel_summary import TunnelSummary, TunnelSummaryDict


class ListTunnelsResponse(SdkBaseModel):
    tunnel_summaries: Optional[list[TunnelSummary]] = Field(default=UNSET, alias="tunnelSummaries")
    """A short description of the tunnels in an Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListTunnelsResponseDict(TypedDict):
    tunnel_summaries: NotRequired[list[TunnelSummaryDict]]
    next_token: NotRequired[str]
