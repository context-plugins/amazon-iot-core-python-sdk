<!-- Generated file — do not edit; regenerated with the SDK. -->

# CertificateProviders — operations

Accessor: `client.certificate_providers` · Source: `amazon_iot_core/apis/certificate_providers.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificate_providers.create_certificate_provider

- **Route**: `POST /certificate-providers/{certificateProviderName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_certificate_provider(certificate_provider_name: str, *, body: CertificateProvidersRequest | CertificateProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_provider_name`
- **Params**: `certificate_provider_name` — path `certificateProviderName` · `body` — JSON body
- **Returns (parsed)**: `CreateCertificateProviderResponse`
- **Returns (raw)**: `ApiResult[CreateCertificateProviderResponse, CreateCertificateProviderErrorBody]`
- **Error**: `CreateCertificateProviderErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateProvidersRequest` | `amazon_iot_core/models/certificate_providers_request.py` |
| `CertificateProvidersRequestDict` | `amazon_iot_core/models/certificate_providers_request.py` |
| `CreateCertificateProviderResponse` | `amazon_iot_core/models/create_certificate_provider_response.py` |
| `CreateCertificateProviderErrorBody` | `amazon_iot_core/errors/create_certificate_provider_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificate_providers.delete_certificate_provider

- **Route**: `DELETE /certificate-providers/{certificateProviderName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_certificate_provider(certificate_provider_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_provider_name`
- **Params**: `certificate_provider_name` — path `certificateProviderName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCertificateProviderErrorBody]`
- **Error**: `DeleteCertificateProviderErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCertificateProviderErrorBody` | `amazon_iot_core/errors/delete_certificate_provider_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificate_providers.describe_certificate_provider

- **Route**: `GET /certificate-providers/{certificateProviderName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_certificate_provider(certificate_provider_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_provider_name`
- **Params**: `certificate_provider_name` — path `certificateProviderName`
- **Returns (parsed)**: `DescribeCertificateProviderResponse`
- **Returns (raw)**: `ApiResult[DescribeCertificateProviderResponse, DescribeCertificateProviderErrorBody]`
- **Error**: `DescribeCertificateProviderErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeCertificateProviderResponse` | `amazon_iot_core/models/describe_certificate_provider_response.py` |
| `DescribeCertificateProviderErrorBody` | `amazon_iot_core/errors/describe_certificate_provider_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificate_providers.list_certificate_providers

- **Route**: `GET /certificate-providers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_certificate_providers(*, next_token: str | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `is_ascending_order` — query `isAscendingOrder`
- **Returns (parsed)**: `ListCertificateProvidersResponse`
- **Returns (raw)**: `ApiResult[ListCertificateProvidersResponse, ListCertificateProvidersErrorBody]`
- **Error**: `ListCertificateProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCertificateProvidersResponse` | `amazon_iot_core/models/list_certificate_providers_response.py` |
| `ListCertificateProvidersErrorBody` | `amazon_iot_core/errors/list_certificate_providers_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.certificate_providers.update_certificate_provider

- **Route**: `PUT /certificate-providers/{certificateProviderName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_certificate_provider(certificate_provider_name: str, *, body: CertificateProvidersRequestUpdateCertificateProvider | CertificateProvidersRequestUpdateCertificateProviderDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_provider_name`
- **Params**: `certificate_provider_name` — path `certificateProviderName` · `body` — JSON body
- **Returns (parsed)**: `UpdateCertificateProviderResponse`
- **Returns (raw)**: `ApiResult[UpdateCertificateProviderResponse, UpdateCertificateProviderErrorBody]`
- **Error**: `UpdateCertificateProviderErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateProvidersRequestUpdateCertificateProvider` | `amazon_iot_core/models/certificate_providers_request_update_certificate_provider.py` |
| `CertificateProvidersRequestUpdateCertificateProviderDict` | `amazon_iot_core/models/certificate_providers_request_update_certificate_provider.py` |
| `UpdateCertificateProviderResponse` | `amazon_iot_core/models/update_certificate_provider_response.py` |
| `UpdateCertificateProviderErrorBody` | `amazon_iot_core/errors/update_certificate_provider_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

