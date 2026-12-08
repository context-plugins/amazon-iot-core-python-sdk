from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_authorizer_api import StatusAwsIoTAuthorizerApiOrStr


class AuthorizerDescription(SdkBaseModel):
    authorizer_name: Optional[str] = Field(default=UNSET, alias="authorizerName")
    """The authorizer name."""

    authorizer_arn: Optional[str] = Field(default=UNSET, alias="authorizerArn")
    """The authorizer ARN."""

    authorizer_function_arn: Optional[str] = Field(default=UNSET, alias="authorizerFunctionArn")
    """The authorizer's Lambda function ARN."""

    token_key_name: Optional[str] = Field(default=UNSET, alias="tokenKeyName")
    """The key used to extract the token from the HTTP headers."""

    token_signing_public_keys: Optional[dict[str, str]] = Field(default=UNSET, alias="tokenSigningPublicKeys")
    """The public keys used to validate the token signature returned by your custom authentication service."""

    status: Optional[StatusAwsIoTAuthorizerApiOrStr] = UNSET
    """The status of the authorizer."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The UNIX timestamp of when the authorizer was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The UNIX timestamp of when the authorizer was last updated."""

    signing_disabled: Optional[bool] = Field(default=UNSET, alias="signingDisabled")
    """Specifies whether IoT validates the token signature in an authorization request."""

    enable_caching_for_http: Optional[bool] = Field(default=UNSET, alias="enableCachingForHttp")
    """When true, the result from the authorizer’s Lambda function is cached for the time specified in
    refreshAfterInSeconds. The cached result is used while the device reuses the same HTTP connection."""


class AuthorizerDescriptionDict(TypedDict):
    authorizer_name: NotRequired[str]
    authorizer_arn: NotRequired[str]
    authorizer_function_arn: NotRequired[str]
    token_key_name: NotRequired[str]
    token_signing_public_keys: NotRequired[dict[str, str]]
    status: NotRequired[StatusAwsIoTAuthorizerApiOrStr]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    signing_disabled: NotRequired[bool]
    enable_caching_for_http: NotRequired[bool]
