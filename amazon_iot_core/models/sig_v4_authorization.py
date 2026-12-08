from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SigV4Authorization(SdkBaseModel):
    signing_region: str = Field(alias="signingRegion")
    """The signing region."""

    service_name: str = Field(alias="serviceName")
    """The service name to use while signing with Sig V4."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the signing role."""


class SigV4AuthorizationDict(TypedDict):
    signing_region: str
    service_name: str
    role_arn: str
