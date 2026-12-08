from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ExplicitDeny(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET
    """The policies that denied the authorization."""


class ExplicitDenyDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
