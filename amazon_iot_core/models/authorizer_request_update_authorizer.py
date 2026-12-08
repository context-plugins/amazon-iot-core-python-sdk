from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_authorizer_request_update_authorizer import StatusAuthorizerRequestUpdateAuthorizerOrStr


class AuthorizerRequestUpdateAuthorizer(SdkBaseModel):
    authorizer_function_arn: Optional[str] = Field(default=UNSET, alias="authorizerFunctionArn")
    """The ARN of the authorizer's Lambda function."""

    token_key_name: Optional[str] = Field(default=UNSET, alias="tokenKeyName")
    """The key used to extract the token from the HTTP headers."""

    token_signing_public_keys: Optional[dict[str, str]] = Field(default=UNSET, alias="tokenSigningPublicKeys")
    """The public keys used to verify the token signature."""

    status: Optional[StatusAuthorizerRequestUpdateAuthorizerOrStr] = UNSET
    """The status of the update authorizer request."""

    enable_caching_for_http: Optional[bool] = Field(default=UNSET, alias="enableCachingForHttp")
    """When true, the result from the authorizer’s Lambda function is cached for the time specified in
    refreshAfterInSeconds. The cached result is used while the device reuses the same HTTP connection."""


class AuthorizerRequestUpdateAuthorizerDict(TypedDict):
    authorizer_function_arn: NotRequired[str]
    token_key_name: NotRequired[str]
    token_signing_public_keys: NotRequired[dict[str, str]]
    status: NotRequired[StatusAuthorizerRequestUpdateAuthorizerOrStr]
    enable_caching_for_http: NotRequired[bool]
