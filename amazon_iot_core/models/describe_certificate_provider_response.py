from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.account_default_for_operation import AccountDefaultForOperationOrStr


class DescribeCertificateProviderResponse(SdkBaseModel):
    certificate_provider_name: Optional[str] = Field(default=UNSET, alias="certificateProviderName")
    """The name of the certificate provider."""

    certificate_provider_arn: Optional[str] = Field(default=UNSET, alias="certificateProviderArn")
    """The ARN of the certificate provider."""

    lambda_function_arn: Optional[str] = Field(default=UNSET, alias="lambdaFunctionArn")
    """The Lambda function ARN that's associated with the certificate provider."""

    account_default_for_operations: Optional[list[AccountDefaultForOperationOrStr]] = Field(
        default=UNSET, alias="accountDefaultForOperations"
    )
    """A list of the operations that the certificate provider will use to generate certificates. Valid value:
    CreateCertificateFromCsr."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date-time string that indicates when the certificate provider was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date-time string that indicates when the certificate provider was last updated."""


class DescribeCertificateProviderResponseDict(TypedDict):
    certificate_provider_name: NotRequired[str]
    certificate_provider_arn: NotRequired[str]
    lambda_function_arn: NotRequired[str]
    account_default_for_operations: NotRequired[list[AccountDefaultForOperationOrStr]]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
