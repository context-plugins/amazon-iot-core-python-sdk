from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_default_for_operation import AccountDefaultForOperationOrStr
from .tag_model import TagModel, TagModelDict


class CertificateProvidersRequest(SdkBaseModel):
    lambda_function_arn: str = Field(alias="lambdaFunctionArn")
    """The ARN of the Lambda function that defines the authentication logic."""

    account_default_for_operations: list[AccountDefaultForOperationOrStr] = Field(alias="accountDefaultForOperations")
    """A list of the operations that the certificate provider will use to generate certificates. Valid value:
    CreateCertificateFromCsr."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A string that you can optionally pass in the CreateCertificateProvider request to make sure the request is
    idempotent."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the certificate provider."""


class CertificateProvidersRequestDict(TypedDict):
    lambda_function_arn: str
    account_default_for_operations: list[AccountDefaultForOperationOrStr]
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
