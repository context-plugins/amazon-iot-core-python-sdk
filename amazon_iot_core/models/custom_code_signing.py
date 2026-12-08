from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_signing_certificate_chain import CodeSigningCertificateChain, CodeSigningCertificateChainDict
from .code_signing_signature import CodeSigningSignature, CodeSigningSignatureDict


class CustomCodeSigning(SdkBaseModel):
    signature: Optional[CodeSigningSignature] = UNSET
    certificate_chain: Optional[CodeSigningCertificateChain] = Field(default=UNSET, alias="certificateChain")
    hash_algorithm: Optional[str] = Field(default=UNSET, alias="hashAlgorithm")
    """The hash algorithm used to code sign the file. You can use a string as the algorithm name if the target
    over-the-air (OTA) update devices are able to verify the signature that was generated using the same signature
    algorithm. For example, FreeRTOS uses SHA256 or SHA1, so you can pass either of them based on which was used for
    generating the signature."""

    signature_algorithm: Optional[str] = Field(default=UNSET, alias="signatureAlgorithm")
    """The signature algorithm used to code sign the file. You can use a string as the algorithm name if the target
    over-the-air (OTA) update devices are able to verify the signature that was generated using the same signature
    algorithm. For example, FreeRTOS uses ECDSA or RSA, so you can pass either of them based on which was used for
    generating the signature."""


class CustomCodeSigningDict(TypedDict):
    signature: NotRequired[CodeSigningSignatureDict]
    certificate_chain: NotRequired[CodeSigningCertificateChainDict]
    hash_algorithm: NotRequired[str]
    signature_algorithm: NotRequired[str]
