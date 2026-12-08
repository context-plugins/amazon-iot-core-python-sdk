<!-- Generated file — do not edit; regenerated with the SDK. -->

# Cacertificates — operations

Accessor: `client.cacertificates` · Source: `amazon_iot_core/apis/cacertificates.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cacertificates.delete_ca_certificate2

- **Route**: `DELETE /cacertificate/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ca_certificate2(certificate_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCaCertificate2ErrorBody]`
- **Error**: `DeleteCaCertificate2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `CertificateStateException` [406] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCaCertificate2ErrorBody` | `amazon_iot_core/errors/delete_ca_certificate2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.cacertificates.describe_ca_certificate2

- **Route**: `GET /cacertificate/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ca_certificate2(certificate_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId`
- **Returns (parsed)**: `DescribeCaCertificateResponse`
- **Returns (raw)**: `ApiResult[DescribeCaCertificateResponse, DescribeCaCertificate2ErrorBody]`
- **Error**: `DescribeCaCertificate2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeCaCertificateResponse` | `amazon_iot_core/models/describe_ca_certificate_response.py` |
| `DescribeCaCertificate2ErrorBody` | `amazon_iot_core/errors/describe_ca_certificate2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.cacertificates.list_ca_certificates

- **Route**: `GET /cacertificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ca_certificates(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, template_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder` · `template_name` — query `templateName`
- **Returns (parsed)**: `ListCaCertificatesResponse`
- **Returns (raw)**: `ApiResult[ListCaCertificatesResponse, ListCaCertificatesErrorBody]`
- **Error**: `ListCaCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCaCertificatesResponse` | `amazon_iot_core/models/list_ca_certificates_response.py` |
| `ListCaCertificatesErrorBody` | `amazon_iot_core/errors/list_ca_certificates_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.cacertificates.register_ca_certificate2

- **Route**: `POST /cacertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_ca_certificate2(*, set_as_active: bool | None = None, allow_auto_registration: bool | None = None, body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `set_as_active` — query `setAsActive` · `allow_auto_registration` — query `allowAutoRegistration` · `body` — JSON body
- **Returns (parsed)**: `RegisterCaCertificateResponse`
- **Returns (raw)**: `ApiResult[RegisterCaCertificateResponse, RegisterCaCertificate2ErrorBody]`
- **Error**: `RegisterCaCertificate2ErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CacertificateRequestRegisterCaCertificate` | `amazon_iot_core/models/cacertificate_request_register_ca_certificate.py` |
| `CacertificateRequestRegisterCaCertificateDict` | `amazon_iot_core/models/cacertificate_request_register_ca_certificate.py` |
| `RegisterCaCertificateResponse` | `amazon_iot_core/models/register_ca_certificate_response.py` |
| `RegisterCaCertificate2ErrorBody` | `amazon_iot_core/errors/register_ca_certificate2_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.cacertificates.update_ca_certificate2

- **Route**: `PUT /cacertificate/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_ca_certificate2(certificate_id: str, *, new_status: NewStatusOrStr | None = None, new_auto_registration_status: NewAutoRegistrationStatusOrStr | None = None, body: CacertificateRequest | CacertificateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId` · `new_status` — query `newStatus` · `new_auto_registration_status` — query `newAutoRegistrationStatus` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCaCertificate2ErrorBody]`
- **Error**: `UpdateCaCertificate2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewStatusOrStr` | `amazon_iot_core/models/enums/new_status.py` |
| `NewAutoRegistrationStatusOrStr` | `amazon_iot_core/models/enums/new_auto_registration_status.py` |
| `CacertificateRequest` | `amazon_iot_core/models/cacertificate_request.py` |
| `CacertificateRequestDict` | `amazon_iot_core/models/cacertificate_request.py` |
| `UpdateCaCertificate2ErrorBody` | `amazon_iot_core/errors/update_ca_certificate2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

