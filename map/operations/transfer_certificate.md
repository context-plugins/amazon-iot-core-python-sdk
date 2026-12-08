<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransferCertificate — operations

Accessor: `client.transfer_certificate` · Source: `amazon_iot_core/apis/transfer_certificate.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transfer_certificate.transfer_certificate

- **Route**: `PATCH /transfer-certificate/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def transfer_certificate(certificate_id: str, target_aws_account: str, *, body: TransferCertificateRequest | TransferCertificateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`, `target_aws_account`
- **Params**: `certificate_id` — path `certificateId` · `target_aws_account` — query `targetAwsAccount` · `body` — JSON body
- **Returns (parsed)**: `TransferCertificateResponse`
- **Returns (raw)**: `ApiResult[TransferCertificateResponse, TransferCertificateErrorBody]`
- **Error**: `TransferCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `CertificateStateException` [406] · `TransferConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TransferCertificateRequest` | `amazon_iot_core/models/transfer_certificate_request.py` |
| `TransferCertificateRequestDict` | `amazon_iot_core/models/transfer_certificate_request.py` |
| `TransferCertificateResponse` | `amazon_iot_core/models/transfer_certificate_response.py` |
| `TransferCertificateErrorBody` | `amazon_iot_core/errors/transfer_certificate_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `CertificateStateException` | `amazon_iot_core/models/certificate_state_exception.py` |
| `TransferConflictException` | `amazon_iot_core/models/transfer_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

