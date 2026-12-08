<!-- Generated file — do not edit; regenerated with the SDK. -->

# CertificatesByCa — operations

Accessor: `client.certificates_by_ca` · Source: `amazon_iot_core/apis/certificates_by_ca.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificates_by_ca.list_certificates_by_ca

- **Route**: `GET /certificates-by-ca/{caCertificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_certificates_by_ca(ca_certificate_id: str, *, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ca_certificate_id`
- **Params**: `ca_certificate_id` — path `caCertificateId` · `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder`
- **Returns (parsed)**: `ListCertificatesByCaResponse`
- **Returns (raw)**: `ApiResult[ListCertificatesByCaResponse, ListCertificatesByCaErrorBody]`
- **Error**: `ListCertificatesByCaErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCertificatesByCaResponse` | `amazon_iot_core/models/list_certificates_by_ca_response.py` |
| `ListCertificatesByCaErrorBody` | `amazon_iot_core/errors/list_certificates_by_ca_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

