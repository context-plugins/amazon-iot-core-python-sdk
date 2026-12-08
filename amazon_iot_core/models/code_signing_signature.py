from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeSigningSignature(SdkBaseModel):
    inline_document: Optional[str] = Field(default=UNSET, alias="inlineDocument")
    """A base64 encoded binary representation of the code signing signature."""


class CodeSigningSignatureDict(TypedDict):
    inline_document: NotRequired[str]
