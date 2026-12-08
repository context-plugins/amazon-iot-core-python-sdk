from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auth_result import AuthResult, AuthResultDict


class TestAuthorizationResponse(SdkBaseModel):
    auth_results: Optional[list[AuthResult]] = Field(default=UNSET, alias="authResults")
    """The authentication results."""


class TestAuthorizationResponseDict(TypedDict):
    auth_results: NotRequired[list[AuthResultDict]]
