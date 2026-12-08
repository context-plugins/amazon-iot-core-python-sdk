from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_default_for_operation import AccountDefaultForOperationOrStr


class CertificateProvidersRequestUpdateCertificateProvider(SdkBaseModel):
    lambda_function_arn: Optional[str] = Field(default=UNSET, alias="lambdaFunctionArn")
    """The Lambda function ARN that's associated with the certificate provider."""

    account_default_for_operations: Optional[list[AccountDefaultForOperationOrStr]] = Field(
        default=UNSET, alias="accountDefaultForOperations"
    )
    """A list of the operations that the certificate provider will use to generate certificates. Valid value:
    CreateCertificateFromCsr."""


class CertificateProvidersRequestUpdateCertificateProviderDict(TypedDict):
    lambda_function_arn: NotRequired[str]
    account_default_for_operations: NotRequired[list[AccountDefaultForOperationOrStr]]
