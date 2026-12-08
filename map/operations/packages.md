<!-- Generated file — do not edit; regenerated with the SDK. -->

# Packages — operations

Accessor: `client.packages` · Source: `amazon_iot_core/apis/packages.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.packages.create_package

- **Route**: `PUT /packages/{packageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_package(package_name: str, *, client_token: str | None = None, body: PackagesRequest | PackagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`
- **Params**: `package_name` — path `packageName` · `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `CreatePackageResponse`
- **Returns (raw)**: `ApiResult[CreatePackageResponse, CreatePackageErrorBody]`
- **Error**: `CreatePackageErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesRequest` | `amazon_iot_core/models/packages_request.py` |
| `PackagesRequestDict` | `amazon_iot_core/models/packages_request.py` |
| `CreatePackageResponse` | `amazon_iot_core/models/create_package_response.py` |
| `CreatePackageErrorBody` | `amazon_iot_core/errors/create_package_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iot_core/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.packages.delete_package

- **Route**: `DELETE /packages/{packageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_package(package_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`
- **Params**: `package_name` — path `packageName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePackageErrorBody]`
- **Error**: `DeletePackageErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePackageErrorBody` | `amazon_iot_core/errors/delete_package_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.packages.get_package

- **Route**: `GET /packages/{packageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_package(package_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`
- **Params**: `package_name` — path `packageName`
- **Returns (parsed)**: `GetPackageResponse`
- **Returns (raw)**: `ApiResult[GetPackageResponse, GetPackageErrorBody]`
- **Error**: `GetPackageErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPackageResponse` | `amazon_iot_core/models/get_package_response.py` |
| `GetPackageErrorBody` | `amazon_iot_core/errors/get_package_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.packages.list_packages

- **Route**: `GET /packages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_packages(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPackagesResponse`
- **Returns (raw)**: `ApiResult[ListPackagesResponse, ListPackagesErrorBody]`
- **Error**: `ListPackagesErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPackagesResponse` | `amazon_iot_core/models/list_packages_response.py` |
| `ListPackagesErrorBody` | `amazon_iot_core/errors/list_packages_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.packages.update_package

- **Route**: `PATCH /packages/{packageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_package(package_name: str, *, client_token: str | None = None, body: PackagesRequestUpdatePackage | PackagesRequestUpdatePackageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`
- **Params**: `package_name` — path `packageName` · `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdatePackageErrorBody]`
- **Error**: `UpdatePackageErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesRequestUpdatePackage` | `amazon_iot_core/models/packages_request_update_package.py` |
| `PackagesRequestUpdatePackageDict` | `amazon_iot_core/models/packages_request_update_package.py` |
| `UpdatePackageErrorBody` | `amazon_iot_core/errors/update_package_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

