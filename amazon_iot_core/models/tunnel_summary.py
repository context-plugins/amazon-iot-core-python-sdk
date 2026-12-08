from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_open import StatusOpenOrStr


class TunnelSummary(SdkBaseModel):
    tunnel_id: Optional[str] = Field(default=UNSET, alias="tunnelId")
    """The unique alpha-numeric identifier for the tunnel."""

    tunnel_arn: Optional[str] = Field(default=UNSET, alias="tunnelArn")
    """The Amazon Resource Name of the tunnel."""

    status: Optional[StatusOpenOrStr] = UNSET
    """The status of a tunnel. Valid values are: Open and Closed."""

    description: Optional[str] = UNSET
    """A description of the tunnel."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time the tunnel was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time the tunnel was last updated."""


class TunnelSummaryDict(TypedDict):
    tunnel_id: NotRequired[str]
    tunnel_arn: NotRequired[str]
    status: NotRequired[StatusOpenOrStr]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
