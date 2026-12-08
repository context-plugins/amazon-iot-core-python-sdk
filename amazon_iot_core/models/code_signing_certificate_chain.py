from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeSigningCertificateChain(SdkBaseModel):
    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name of the certificate."""

    inline_document: Optional[str] = Field(default=UNSET, alias="inlineDocument")
    """A base64 encoded binary representation of the code signing certificate chain."""


class CodeSigningCertificateChainDict(TypedDict):
    certificate_name: NotRequired[str]
    inline_document: NotRequired[str]
