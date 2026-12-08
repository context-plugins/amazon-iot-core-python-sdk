<!-- Generated file — do not edit; regenerated with the SDK. -->

# KeysAndCertificate — operations

Accessor: `client.keys_and_certificate` · Source: `amazon_iot_core/apis/keys_and_certificate.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.keys_and_certificate.create_keys_and_certificate

- **Route**: `POST /keys-and-certificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_keys_and_certificate(*, set_as_active: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `set_as_active` — query `setAsActive`
- **Returns (parsed)**: `CreateKeysAndCertificateResponse`
- **Returns (raw)**: `ApiResult[CreateKeysAndCertificateResponse, CreateKeysAndCertificateErrorBody]`
- **Error**: `CreateKeysAndCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateKeysAndCertificateResponse` | `amazon_iot_core/models/create_keys_and_certificate_response.py` |
| `CreateKeysAndCertificateErrorBody` | `amazon_iot_core/errors/create_keys_and_certificate_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

