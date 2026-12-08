from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_config import AuthorizerConfig, AuthorizerConfigDict
from .client_certificate_config import ClientCertificateConfig, ClientCertificateConfigDict
from .enums.application_protocol import ApplicationProtocolOrStr
from .enums.authentication_type import AuthenticationTypeOrStr
from .enums.service_type_domain_configurations_request import ServiceTypeDomainConfigurationsRequestOrStr
from .server_certificate_config import ServerCertificateConfig, ServerCertificateConfigDict
from .tag_model import TagModel, TagModelDict
from .tls_config import TlsConfig, TlsConfigDict


class DomainConfigurationsRequest(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The name of the domain."""

    server_certificate_arns: Optional[list[str]] = Field(default=UNSET, alias="serverCertificateArns")
    """The ARNs of the certificates that IoT passes to the device during the TLS handshake. Currently you can specify
    only one certificate ARN. This value is not required for Amazon Web Services-managed domains."""

    validation_certificate_arn: Optional[str] = Field(default=UNSET, alias="validationCertificateArn")
    """The certificate used to validate the server certificate and prove domain name ownership. This certificate must be
    signed by a public certificate authority. This value is not required for Amazon Web Services-managed domains."""

    authorizer_config: Optional[AuthorizerConfig] = Field(default=UNSET, alias="authorizerConfig")
    service_type: Optional[ServiceTypeDomainConfigurationsRequestOrStr] = Field(default=UNSET, alias="serviceType")
    """The type of service delivered by the endpoint. Amazon Web Services IoT Core currently supports only the DATA
    service type."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the domain configuration. For URI Request parameters use format:
    ...key1=value1&key2=value2... For the CLI command-line parameter use format: &&tags "key1=value1&key2=value2..." For
    the cli-input-json file use format: "tags": "key1=value1&key2=value2..."
    """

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


class DomainConfigurationsRequestDict(TypedDict):
    domain_name: NotRequired[str]
    server_certificate_arns: NotRequired[list[str]]
    validation_certificate_arn: NotRequired[str]
    authorizer_config: NotRequired[AuthorizerConfigDict]
    service_type: NotRequired[ServiceTypeDomainConfigurationsRequestOrStr]
    tags: NotRequired[list[TagModelDict]]
    tls_config: NotRequired[TlsConfigDict]
    server_certificate_config: NotRequired[ServerCertificateConfigDict]
    authentication_type: NotRequired[AuthenticationTypeOrStr]
    application_protocol: NotRequired[ApplicationProtocolOrStr]
    client_certificate_config: NotRequired[ClientCertificateConfigDict]
