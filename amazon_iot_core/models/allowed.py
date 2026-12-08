from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class Allowed(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET
    """A list of policies that allowed the authentication."""


class AllowedDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
