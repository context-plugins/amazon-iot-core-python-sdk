from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allowed import Allowed, AllowedDict
from .auth_info import AuthInfo, AuthInfoDict
from .denied import Denied, DeniedDict
from .enums.auth_decision import AuthDecisionOrStr


class AuthResult(SdkBaseModel):
    auth_info: Optional[AuthInfo] = Field(default=UNSET, alias="authInfo")
    allowed: Optional[Allowed] = UNSET
    denied: Optional[Denied] = UNSET
    auth_decision: Optional[AuthDecisionOrStr] = Field(default=UNSET, alias="authDecision")
    """The final authorization decision of this scenario. Multiple statements are taken into account when determining
    the authorization decision. An explicit deny statement can override multiple allow statements."""

    missing_context_values: Optional[list[str]] = Field(default=UNSET, alias="missingContextValues")
    """Contains any missing context values found while evaluating policy."""


class AuthResultDict(TypedDict):
    auth_info: NotRequired[AuthInfoDict]
    allowed: NotRequired[AllowedDict]
    denied: NotRequired[DeniedDict]
    auth_decision: NotRequired[AuthDecisionOrStr]
    missing_context_values: NotRequired[list[str]]
