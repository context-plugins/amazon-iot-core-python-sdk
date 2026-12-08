from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auth_info import AuthInfo, AuthInfoDict


class TestAuthorizationRequest(SdkBaseModel):
    principal: Optional[str] = UNSET
    """The principal. Valid principals are CertificateArn (arn:aws:iot:region:accountId:cert/certificateId) and
    CognitoId (region:id)."""

    cognito_identity_pool_id: Optional[str] = Field(default=UNSET, alias="cognitoIdentityPoolId")
    """The Cognito identity pool ID."""

    auth_infos: list[AuthInfo] = Field(alias="authInfos")
    """A list of authorization info objects. Simulating authorization will create a response for each authInfo object in
    the list."""

    policy_names_to_add: Optional[list[str]] = Field(default=UNSET, alias="policyNamesToAdd")
    """When testing custom authorization, the policies specified here are treated as if they are attached to the
    principal being authorized."""

    policy_names_to_skip: Optional[list[str]] = Field(default=UNSET, alias="policyNamesToSkip")
    """When testing custom authorization, the policies specified here are treated as if they are not attached to the
    principal being authorized."""


class TestAuthorizationRequestDict(TypedDict):
    principal: NotRequired[str]
    cognito_identity_pool_id: NotRequired[str]
    auth_infos: list[AuthInfoDict]
    policy_names_to_add: NotRequired[list[str]]
    policy_names_to_skip: NotRequired[list[str]]
