from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ImplicitDeny(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET
    """Policies that don't contain a matching allow or deny statement for the specified action on the specified
    resource."""


class ImplicitDenyDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
