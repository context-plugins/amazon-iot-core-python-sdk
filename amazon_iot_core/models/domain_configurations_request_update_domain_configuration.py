from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_config import AuthorizerConfig, AuthorizerConfigDict
from .client_certificate_config import ClientCertificateConfig, ClientCertificateConfigDict
from .enums.application_protocol import ApplicationProtocolOrStr
from .enums.authentication_type import AuthenticationTypeOrStr
from .enums.domain_configuration_status_domain_configurations_request import (
    DomainConfigurationStatusDomainConfigurationsRequestOrStr,
)
from .server_certificate_config import ServerCertificateConfig, ServerCertificateConfigDict
from .tls_config import TlsConfig, TlsConfigDict


class DomainConfigurationsRequestUpdateDomainConfiguration(SdkBaseModel):
    authorizer_config: Optional[AuthorizerConfig] = Field(default=UNSET, alias="authorizerConfig")
    domain_configuration_status: Optional[DomainConfigurationStatusDomainConfigurationsRequestOrStr] = Field(
        default=UNSET, alias="domainConfigurationStatus"
    )
    """The status to which the domain configuration should be updated."""

    remove_authorizer_config: Optional[bool] = Field(default=UNSET, alias="removeAuthorizerConfig")
    """Removes the authorization configuration from a domain."""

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


class DomainConfigurationsRequestUpdateDomainConfigurationDict(TypedDict):
    authorizer_config: NotRequired[AuthorizerConfigDict]
    domain_configuration_status: NotRequired[DomainConfigurationStatusDomainConfigurationsRequestOrStr]
    remove_authorizer_config: NotRequired[bool]
    tls_config: NotRequired[TlsConfigDict]
    server_certificate_config: NotRequired[ServerCertificateConfigDict]
    authentication_type: NotRequired[AuthenticationTypeOrStr]
    application_protocol: NotRequired[ApplicationProtocolOrStr]
    client_certificate_config: NotRequired[ClientCertificateConfigDict]
