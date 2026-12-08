from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .explicit_deny import ExplicitDeny, ExplicitDenyDict
from .implicit_deny import ImplicitDeny, ImplicitDenyDict


class Denied(SdkBaseModel):
    implicit_deny: Optional[ImplicitDeny] = Field(default=UNSET, alias="implicitDeny")
    explicit_deny: Optional[ExplicitDeny] = Field(default=UNSET, alias="explicitDeny")


class DeniedDict(TypedDict):
    implicit_deny: NotRequired[ImplicitDenyDict]
    explicit_deny: NotRequired[ExplicitDenyDict]
