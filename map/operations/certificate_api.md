<!-- Generated file — do not edit; regenerated with the SDK. -->

# CertificateApi — operations

Accessor: `client.certificate_api` · Source: `amazon_iot_core/apis/certificate_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificate_api.register_certificate

- **Route**: `POST /certificate/register`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_certificate(*, set_as_active: bool | None = None, body: CertificateRegisterRequest | CertificateRegisterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `set_as_active` — query `setAsActive` · `body` — JSON body
- **Returns (parsed)**: `RegisterCertificateResponse`
- **Returns (raw)**: `ApiResult[RegisterCertificateResponse, RegisterCertificateErrorBody]`
- **Error**: `RegisterCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `UnauthorizedException` [401] · `CertificateStateException` [406] · `CertificateConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateRegisterRequest` | `amazon_iot_core/models/certificate_register_request.py` |
| `CertificateRegisterRequestDict` | `amazon_iot_core/models/certificate_register_request.py` |
| `RegisterCertificateResponse` | `amazon_iot_core/models/register_certificate_response.py` |
| `RegisterCertificateErrorBody` | `amazon_iot_core/errors/register_certificate_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `CertificateConflictException` | `amazon_iot_core/models/certificate_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificate_api.register_certificate_without_ca

- **Route**: `POST /certificate/register-no-ca`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_certificate_without_ca(*, body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterCertificateWithoutCaResponse`
- **Returns (raw)**: `ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCaErrorBody]`
- **Error**: `RegisterCertificateWithoutCaErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `UnauthorizedException` [401] · `CertificateStateException` [406] · `ResourceAlreadyExistsException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateRegisterNoCaRequest` | `amazon_iot_core/models/certificate_register_no_ca_request.py` |
| `CertificateRegisterNoCaRequestDict` | `amazon_iot_core/models/certificate_register_no_ca_request.py` |
| `RegisterCertificateWithoutCaResponse` | `amazon_iot_core/models/register_certificate_without_ca_response.py` |
| `RegisterCertificateWithoutCaErrorBody` | `amazon_iot_core/errors/register_certificate_without_ca_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

