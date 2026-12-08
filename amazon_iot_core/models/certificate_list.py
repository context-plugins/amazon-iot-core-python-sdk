from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.signing_alg import SigningAlgOrStr


class CertificateList(SdkBaseModel):
    signing_alg: SigningAlgOrStr = Field(alias="SigningAlg")
    """The certificate chain algorithm provided by sidewalk."""

    value: str = Field(alias="Value")
    """The value of the chosen sidewalk certificate."""


class CertificateListDict(TypedDict):
    signing_alg: SigningAlgOrStr
    value: str
