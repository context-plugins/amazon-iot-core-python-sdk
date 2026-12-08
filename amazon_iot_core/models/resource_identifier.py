from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .issuer_certificate_identifier import IssuerCertificateIdentifier, IssuerCertificateIdentifierDict
from .policy_version_identifier import PolicyVersionIdentifier, PolicyVersionIdentifierDict


class ResourceIdentifier(SdkBaseModel):
    device_certificate_id: Optional[str] = Field(default=UNSET, alias="deviceCertificateId")
    """The ID of the certificate attached to the resource."""

    ca_certificate_id: Optional[str] = Field(default=UNSET, alias="caCertificateId")
    """The ID of the CA certificate used to authorize the certificate."""

    cognito_identity_pool_id: Optional[str] = Field(default=UNSET, alias="cognitoIdentityPoolId")
    """The ID of the Amazon Cognito identity pool."""

    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The client ID."""

    policy_version_identifier: Optional[PolicyVersionIdentifier] = Field(default=UNSET, alias="policyVersionIdentifier")
    account: Optional[str] = UNSET
    """The account with which the resource is associated."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="iamRoleArn")
    """The ARN of the IAM role that has overly permissive actions."""

    role_alias_arn: Optional[str] = Field(default=UNSET, alias="roleAliasArn")
    """The ARN of the role alias that has overly permissive actions."""

    issuer_certificate_identifier: Optional[IssuerCertificateIdentifier] = Field(
        default=UNSET, alias="issuerCertificateIdentifier"
    )
    device_certificate_arn: Optional[str] = Field(default=UNSET, alias="deviceCertificateArn")
    """The ARN of the identified device certificate."""


class ResourceIdentifierDict(TypedDict):
    device_certificate_id: NotRequired[str]
    ca_certificate_id: NotRequired[str]
    cognito_identity_pool_id: NotRequired[str]
    client_id: NotRequired[str]
    policy_version_identifier: NotRequired[PolicyVersionIdentifierDict]
    account: NotRequired[str]
    iam_role_arn: NotRequired[str]
    role_alias_arn: NotRequired[str]
    issuer_certificate_identifier: NotRequired[IssuerCertificateIdentifierDict]
    device_certificate_arn: NotRequired[str]
