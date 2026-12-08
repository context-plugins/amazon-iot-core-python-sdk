from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorizerConfig(SdkBaseModel):
    default_authorizer_name: Optional[str] = Field(default=UNSET, alias="defaultAuthorizerName")
    """The name of the authorization service for a domain configuration."""

    allow_authorizer_override: Optional[bool] = Field(default=UNSET, alias="allowAuthorizerOverride")
    """A Boolean that specifies whether the domain configuration's authorization service can be overridden."""


class AuthorizerConfigDict(TypedDict):
    default_authorizer_name: NotRequired[str]
    allow_authorizer_override: NotRequired[bool]
