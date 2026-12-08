from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorizer_config import AuthorizerConfig, AuthorizerConfigDict
from .client_certificate_config import ClientCertificateConfig, ClientCertificateConfigDict
from .enums.application_protocol import ApplicationProtocolOrStr
from .enums.authentication_type import AuthenticationTypeOrStr
from .enums.domain_configuration_status import DomainConfigurationStatusOrStr
from .enums.domain_type import DomainTypeOrStr
from .enums.service_type import ServiceTypeOrStr
from .server_certificate_config import ServerCertificateConfig, ServerCertificateConfigDict
from .server_certificate_summary import ServerCertificateSummary, ServerCertificateSummaryDict
from .tls_config import TlsConfig, TlsConfigDict


class DescribeDomainConfigurationResponse(SdkBaseModel):
    domain_configuration_name: Optional[str] = Field(default=UNSET, alias="domainConfigurationName")
    """The name of the domain configuration."""

    domain_configuration_arn: Optional[str] = Field(default=UNSET, alias="domainConfigurationArn")
    """The ARN of the domain configuration."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The name of the domain."""

    server_certificates: Optional[list[ServerCertificateSummary]] = Field(default=UNSET, alias="serverCertificates")
    """A list containing summary information about the server certificate included in the domain configuration."""

    authorizer_config: Optional[AuthorizerConfig] = Field(default=UNSET, alias="authorizerConfig")
    domain_configuration_status: Optional[DomainConfigurationStatusOrStr] = Field(
        default=UNSET, alias="domainConfigurationStatus"
    )
    """A Boolean value that specifies the current state of the domain configuration."""

    service_type: Optional[ServiceTypeOrStr] = Field(default=UNSET, alias="serviceType")
    """The type of service delivered by the endpoint."""

    domain_type: Optional[DomainTypeOrStr] = Field(default=UNSET, alias="domainType")
    """The type of the domain."""

    last_status_change_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChangeDate")
    """The date and time the domain configuration's status was last changed."""

    tls_config: Optional[TlsConfig] = Field(default=UNSET, alias="tlsConfig")
    server_certificate_config: Optional[ServerCertificateConfig] = Field(default=UNSET, alias="serverCertificateConfig")
    authentication_type: Optional[AuthenticationTypeOrStr] = Field(default=UNSET, alias="authenticationType")
    """An enumerated string that speciﬁes the authentication type. CUSTOM_AUTH_X509 - Use custom authentication and
    authorization with additional details from the X.509 client certificate. CUSTOM_AUTH - Use custom authentication and
    authorization. For more information, see Custom authentication and authorization. AWS_X509 - Use X.509 client
    certificates without custom authentication and authorization. For more information, see X.509 client certificates.
    AWS_SIGV4 - Use Amazon Web Services Signature Version 4. For more information, see IAM users, groups, and roles.
    DEFAULT - Use a combination of port"""

    application_protocol: Optional[ApplicationProtocolOrStr] = Field(default=UNSET, alias="applicationProtocol")
    """An enumerated string that speciﬁes the application-layer protocol. SECURE_MQTT - MQTT over TLS. MQTT_WSS - MQTT
    over WebSocket. HTTPS - HTTP over TLS. DEFAULT - Use a combination of port and Application Layer Protocol
    Negotiation (ALPN) to specify application_layer protocol. For more information, see Device communication
    protocols."""

    client_certificate_config: Optional[ClientCertificateConfig] = Field(default=UNSET, alias="clientCertificateConfig")


class DescribeDomainConfigurationResponseDict(TypedDict):
    domain_configuration_name: NotRequired[str]
    domain_configuration_arn: NotRequired[str]
    domain_name: NotRequired[str]
    server_certificates: NotRequired[list[ServerCertificateSummaryDict]]
    authorizer_config: NotRequired[AuthorizerConfigDict]
    domain_configuration_status: NotRequired[DomainConfigurationStatusOrStr]
    service_type: NotRequired[ServiceTypeOrStr]
    domain_type: NotRequired[DomainTypeOrStr]
    last_status_change_date: NotRequired[RFC3339DateTime]
    tls_config: NotRequired[TlsConfigDict]
    server_certificate_config: NotRequired[ServerCertificateConfigDict]
    authentication_type: NotRequired[AuthenticationTypeOrStr]
    application_protocol: NotRequired[ApplicationProtocolOrStr]
    client_certificate_config: NotRequired[ClientCertificateConfigDict]
