from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterThingResponse(SdkBaseModel):
    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    """The certificate data, in PEM format."""

    resource_arns: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceArns")
    """ARNs for the generated resources."""


class RegisterThingResponseDict(TypedDict):
    certificate_pem: NotRequired[str]
    resource_arns: NotRequired[dict[str, str]]
