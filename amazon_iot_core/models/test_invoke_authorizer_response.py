from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestInvokeAuthorizerResponse(SdkBaseModel):
    is_authenticated: Optional[bool] = Field(default=UNSET, alias="isAuthenticated")
    """True if the token is authenticated, otherwise false."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The principal ID."""

    policy_documents: Optional[list[str]] = Field(default=UNSET, alias="policyDocuments")
    """IAM policy documents."""

    refresh_after_in_seconds: Optional[int] = Field(default=UNSET, alias="refreshAfterInSeconds")
    """The number of seconds after which the temporary credentials are refreshed."""

    disconnect_after_in_seconds: Optional[int] = Field(default=UNSET, alias="disconnectAfterInSeconds")
    """The number of seconds after which the connection is terminated."""


class TestInvokeAuthorizerResponseDict(TypedDict):
    is_authenticated: NotRequired[bool]
    principal_id: NotRequired[str]
    policy_documents: NotRequired[list[str]]
    refresh_after_in_seconds: NotRequired[int]
    disconnect_after_in_seconds: NotRequired[int]
