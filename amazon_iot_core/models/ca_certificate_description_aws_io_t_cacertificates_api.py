from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .certificate_validity import CertificateValidity, CertificateValidityDict
from .enums.auto_registration_status import AutoRegistrationStatusOrStr
from .enums.certificate_mode import CertificateModeOrStr
from .enums.status_ca_certificate_description import StatusCaCertificateDescriptionOrStr


class CaCertificateDescriptionAwsIoTCacertificatesApi(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The CA certificate ARN."""

    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    """The CA certificate ID."""

    status: Optional[StatusCaCertificateDescriptionOrStr] = UNSET
    """The status of a CA certificate."""

    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    """The CA certificate data, in PEM format."""

    owned_by: Optional[str] = Field(default=UNSET, alias="ownedBy")
    """The owner of the CA certificate."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the CA certificate was created."""

    auto_registration_status: Optional[AutoRegistrationStatusOrStr] = Field(
        default=UNSET, alias="autoRegistrationStatus"
    )
    """Whether the CA certificate configured for auto registration of device certificates. Valid values are "ENABLE" and
    "DISABLE"
    """

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date the CA certificate was last modified."""

    customer_version: Optional[int] = Field(default=UNSET, alias="customerVersion")
    """The customer version of the CA certificate."""

    generation_id: Optional[str] = Field(default=UNSET, alias="generationId")
    """The generation ID of the CA certificate."""

    validity: Optional[CertificateValidity] = UNSET
    certificate_mode: Optional[CertificateModeOrStr] = Field(default=UNSET, alias="certificateMode")
    """The mode of the CA. All the device certificates that are registered using this CA will be registered in the same
    mode as the CA. For more information about certificate mode for device certificates, see certificate mode."""


class CaCertificateDescriptionAwsIoTCacertificatesApiDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    status: NotRequired[StatusCaCertificateDescriptionOrStr]
    certificate_pem: NotRequired[str]
    owned_by: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    auto_registration_status: NotRequired[AutoRegistrationStatusOrStr]
    last_modified_date: NotRequired[RFC3339DateTime]
    customer_version: NotRequired[int]
    generation_id: NotRequired[str]
    validity: NotRequired[CertificateValidityDict]
    certificate_mode: NotRequired[CertificateModeOrStr]
