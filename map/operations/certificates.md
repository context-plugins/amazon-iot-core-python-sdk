<!-- Generated file — do not edit; regenerated with the SDK. -->

# Certificates — operations

Accessor: `client.certificates` · Source: `amazon_iot_core/apis/certificates.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificates.associate_wireless_gateway_with_certificate

- **Route**: `PUT /wireless-gateways/{Id}/certificate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_wireless_gateway_with_certificate(id_: str, *, body: WirelessGatewaysCertificateRequest | WirelessGatewaysCertificateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `AssociateWirelessGatewayWithCertificateResponse`
- **Returns (raw)**: `ApiResult[AssociateWirelessGatewayWithCertificateResponse, AssociateWirelessGatewayWithCertificateErrorBody]`
- **Error**: `AssociateWirelessGatewayWithCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessGatewaysCertificateRequest` | `amazon_iot_core/models/wireless_gateways_certificate_request.py` |
| `WirelessGatewaysCertificateRequestDict` | `amazon_iot_core/models/wireless_gateways_certificate_request.py` |
| `AssociateWirelessGatewayWithCertificateResponse` | `amazon_iot_core/models/associate_wireless_gateway_with_certificate_response.py` |
| `AssociateWirelessGatewayWithCertificateErrorBody` | `amazon_iot_core/errors/associate_wireless_gateway_with_certificate_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.certificates.create_certificate_from_csr

- **Route**: `POST /certificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_certificate_from_csr(*, set_as_active: bool | None = None, body: CertificatesRequest | CertificatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `set_as_active` — query `setAsActive` · `body` — JSON body
- **Returns (parsed)**: `CreateCertificateFromCsrResponse`
- **Returns (raw)**: `ApiResult[CreateCertificateFromCsrResponse, CreateCertificateFromCsrErrorBody]`
- **Error**: `CreateCertificateFromCsrErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificatesRequest` | `amazon_iot_core/models/certificates_request.py` |
| `CertificatesRequestDict` | `amazon_iot_core/models/certificates_request.py` |
| `CreateCertificateFromCsrResponse` | `amazon_iot_core/models/create_certificate_from_csr_response.py` |
| `CreateCertificateFromCsrErrorBody` | `amazon_iot_core/errors/create_certificate_from_csr_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificates.delete_certificate

- **Route**: `DELETE /certificates/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_certificate(certificate_id: str, *, force_delete: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId` · `force_delete` — query `forceDelete`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteCertificateErrorBody]`
- **Error**: `DeleteCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `CertificateStateException` [406] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCertificateErrorBody` | `amazon_iot_core/errors/delete_certificate_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificates.describe_certificate

- **Route**: `GET /certificates/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_certificate(certificate_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId`
- **Returns (parsed)**: `DescribeCertificateResponse`
- **Returns (raw)**: `ApiResult[DescribeCertificateResponse, DescribeCertificateErrorBody]`
- **Error**: `DescribeCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeCertificateResponse` | `amazon_iot_core/models/describe_certificate_response.py` |
| `DescribeCertificateErrorBody` | `amazon_iot_core/errors/describe_certificate_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificates.disassociate_wireless_gateway_from_certificate

- **Route**: `DELETE /wireless-gateways/{Id}/certificate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_wireless_gateway_from_certificate(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateWirelessGatewayFromCertificateErrorBody]`
- **Error**: `DisassociateWirelessGatewayFromCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateWirelessGatewayFromCertificateErrorBody` | `amazon_iot_core/errors/disassociate_wireless_gateway_from_certificate_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.certificates.get_wireless_gateway_certificate

- **Route**: `GET /wireless-gateways/{Id}/certificate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_gateway_certificate(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetWirelessGatewayCertificateResponse`
- **Returns (raw)**: `ApiResult[GetWirelessGatewayCertificateResponse, GetWirelessGatewayCertificateErrorBody]`
- **Error**: `GetWirelessGatewayCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWirelessGatewayCertificateResponse` | `amazon_iot_core/models/get_wireless_gateway_certificate_response.py` |
| `GetWirelessGatewayCertificateErrorBody` | `amazon_iot_core/errors/get_wireless_gateway_certificate_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.certificates.list_certificates

- **Route**: `GET /certificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_certificates(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder`
- **Returns (parsed)**: `ListCertificatesResponse`
- **Returns (raw)**: `ApiResult[ListCertificatesResponse, ListCertificatesErrorBody]`
- **Error**: `ListCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCertificatesResponse` | `amazon_iot_core/models/list_certificates_response.py` |
| `ListCertificatesErrorBody` | `amazon_iot_core/errors/list_certificates_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificates.register_certificate2

- **Route**: `POST /certificate/register`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_certificate2(*, set_as_active: bool | None = None, body: CertificateRegisterRequestAwsIoTCertificatesApi | CertificateRegisterRequestAwsIoTCertificatesApiDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `set_as_active` — query `setAsActive` · `body` — JSON body
- **Returns (parsed)**: `RegisterCertificateResponse`
- **Returns (raw)**: `ApiResult[RegisterCertificateResponse, RegisterCertificate2ErrorBody]`
- **Error**: `RegisterCertificate2ErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `UnauthorizedException` [401] · `CertificateStateException` [406] · `CertificateConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateRegisterRequestAwsIoTCertificatesApi` | `amazon_iot_core/models/certificate_register_request_aws_io_t_certificates_api.py` |
| `CertificateRegisterRequestAwsIoTCertificatesApiDict` | `amazon_iot_core/models/certificate_register_request_aws_io_t_certificates_api.py` |
| `RegisterCertificateResponse` | `amazon_iot_core/models/register_certificate_response.py` |
| `RegisterCertificate2ErrorBody` | `amazon_iot_core/errors/register_certificate2_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `CertificateConflictException` | `amazon_iot_core/models/certificate_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificates.register_certificate_without_ca2

- **Route**: `POST /certificate/register-no-ca`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_certificate_without_ca2(*, body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterCertificateWithoutCaResponse`
- **Returns (raw)**: `ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCa2ErrorBody]`
- **Error**: `RegisterCertificateWithoutCa2ErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `UnauthorizedException` [401] · `CertificateStateException` [406] · `ResourceAlreadyExistsException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateRegisterNoCaRequest` | `amazon_iot_core/models/certificate_register_no_ca_request.py` |
| `CertificateRegisterNoCaRequestDict` | `amazon_iot_core/models/certificate_register_no_ca_request.py` |
| `RegisterCertificateWithoutCaResponse` | `amazon_iot_core/models/register_certificate_without_ca_response.py` |
| `RegisterCertificateWithoutCa2ErrorBody` | `amazon_iot_core/errors/register_certificate_without_ca2_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificates.update_certificate

- **Route**: `PUT /certificates/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_certificate(certificate_id: str, new_status: NewStatusAwsIoTCertificatesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`, `new_status`
- **Params**: `certificate_id` — path `certificateId` · `new_status` — query `newStatus`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCertificateErrorBody]`
- **Error**: `UpdateCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `CertificateStateException` [406] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewStatusAwsIoTCertificatesApiOrStr` | `amazon_iot_core/models/enums/new_status_aws_io_t_certificates_api.py` |
| `UpdateCertificateErrorBody` | `amazon_iot_core/errors/update_certificate_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

