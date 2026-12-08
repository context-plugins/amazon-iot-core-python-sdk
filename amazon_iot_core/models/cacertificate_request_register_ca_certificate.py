from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.certificate_mode_cacertificate_request import CertificateModeCacertificateRequestOrStr
from .registration_config import RegistrationConfig, RegistrationConfigDict
from .tag_model import TagModel, TagModelDict


class CacertificateRequestRegisterCaCertificate(SdkBaseModel):
    ca_certificate: str = Field(alias="caCertificate")
    """The CA certificate."""

    verification_certificate: Optional[str] = Field(default=UNSET, alias="verificationCertificate")
    """The private key verification certificate. If certificateMode is SNI_ONLY, the verificationCertificate field must
    be empty. If certificateMode is DEFAULT or not provided, the verificationCertificate field must not be empty."""

    registration_config: Optional[RegistrationConfig] = Field(default=UNSET, alias="registrationConfig")
    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the CA certificate. For URI Request parameters use format:
    ...key1=value1&key2=value2... For the CLI command-line parameter use format: &&tags "key1=value1&key2=value2..." For
    the cli-input-json file use format: "tags": "key1=value1&key2=value2..."
    """

    certificate_mode: Optional[CertificateModeCacertificateRequestOrStr] = Field(default=UNSET, alias="certificateMode")
    """Describes the certificate mode in which the Certificate Authority (CA) will be registered. If the
    verificationCertificate field is not provided, set certificateMode to be SNI_ONLY. If the verificationCertificate
    field is provided, set certificateMode to be DEFAULT. When certificateMode is not provided, it defaults to DEFAULT.
    All the device certificates that are registered using this CA will be registered in the same certificate mode as the
    CA. For more information about certificate mode for device certificates, see certificate mode."""


class CacertificateRequestRegisterCaCertificateDict(TypedDict):
    ca_certificate: str
    verification_certificate: NotRequired[str]
    registration_config: NotRequired[RegistrationConfigDict]
    tags: NotRequired[list[TagModelDict]]
    certificate_mode: NotRequired[CertificateModeCacertificateRequestOrStr]
