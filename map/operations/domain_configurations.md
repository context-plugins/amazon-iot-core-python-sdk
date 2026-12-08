<!-- Generated file — do not edit; regenerated with the SDK. -->

# DomainConfigurations — operations

Accessor: `client.domain_configurations` · Source: `amazon_iot_core/apis/domain_configurations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain_configurations.create_domain_configuration

- **Route**: `POST /domainConfigurations/{domainConfigurationName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_domain_configuration(domain_configuration_name: str, *, body: DomainConfigurationsRequest | DomainConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`
- **Params**: `domain_configuration_name` — path `domainConfigurationName` · `body` — JSON body
- **Returns (parsed)**: `CreateDomainConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateDomainConfigurationResponse, CreateDomainConfigurationErrorBody]`
- **Error**: `CreateDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `UnauthorizedException` [401] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainConfigurationsRequest` | `amazon_iot_core/models/domain_configurations_request.py` |
| `DomainConfigurationsRequestDict` | `amazon_iot_core/models/domain_configurations_request.py` |
| `CreateDomainConfigurationResponse` | `amazon_iot_core/models/create_domain_configuration_response.py` |
| `CreateDomainConfigurationErrorBody` | `amazon_iot_core/errors/create_domain_configuration_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.domain_configurations.delete_domain_configuration

- **Route**: `DELETE /domainConfigurations/{domainConfigurationName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_domain_configuration(domain_configuration_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`
- **Params**: `domain_configuration_name` — path `domainConfigurationName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDomainConfigurationErrorBody]`
- **Error**: `DeleteDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainConfigurationErrorBody` | `amazon_iot_core/errors/delete_domain_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.domain_configurations.describe_domain_configuration

- **Route**: `GET /domainConfigurations/{domainConfigurationName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_domain_configuration(domain_configuration_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`
- **Params**: `domain_configuration_name` — path `domainConfigurationName`
- **Returns (parsed)**: `DescribeDomainConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainConfigurationResponse, DescribeDomainConfigurationErrorBody]`
- **Error**: `DescribeDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainConfigurationResponse` | `amazon_iot_core/models/describe_domain_configuration_response.py` |
| `DescribeDomainConfigurationErrorBody` | `amazon_iot_core/errors/describe_domain_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.domain_configurations.list_domain_configurations

- **Route**: `GET /domainConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_domain_configurations(*, marker: str | None = None, page_size: int | None = None, service_type: ServiceTypeListDomainConfigurationsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `marker` — query · `page_size` — query `pageSize` · `service_type` — query `serviceType`
- **Returns (parsed)**: `ListDomainConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListDomainConfigurationsResponse, ListDomainConfigurationsErrorBody]`
- **Error**: `ListDomainConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceTypeListDomainConfigurationsOrStr` | `amazon_iot_core/models/enums/service_type_list_domain_configurations.py` |
| `ListDomainConfigurationsResponse` | `amazon_iot_core/models/list_domain_configurations_response.py` |
| `ListDomainConfigurationsErrorBody` | `amazon_iot_core/errors/list_domain_configurations_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.domain_configurations.update_domain_configuration

- **Route**: `PUT /domainConfigurations/{domainConfigurationName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_domain_configuration(domain_configuration_name: str, *, body: DomainConfigurationsRequestUpdateDomainConfiguration | DomainConfigurationsRequestUpdateDomainConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`
- **Params**: `domain_configuration_name` — path `domainConfigurationName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateDomainConfigurationResponse, UpdateDomainConfigurationErrorBody]`
- **Error**: `UpdateDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainConfigurationsRequestUpdateDomainConfiguration` | `amazon_iot_core/models/domain_configurations_request_update_domain_configuration.py` |
| `DomainConfigurationsRequestUpdateDomainConfigurationDict` | `amazon_iot_core/models/domain_configurations_request_update_domain_configuration.py` |
| `UpdateDomainConfigurationResponse` | `amazon_iot_core/models/update_domain_configuration_response.py` |
| `UpdateDomainConfigurationErrorBody` | `amazon_iot_core/errors/update_domain_configuration_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

