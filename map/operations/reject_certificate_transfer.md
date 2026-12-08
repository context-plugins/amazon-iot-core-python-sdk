<!-- Generated file — do not edit; regenerated with the SDK. -->

# RejectCertificateTransfer — operations

Accessor: `client.reject_certificate_transfer` · Source: `amazon_iot_core/apis/reject_certificate_transfer.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reject_certificate_transfer.reject_certificate_transfer

- **Route**: `PATCH /reject-certificate-transfer/{certificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_certificate_transfer(certificate_id: str, *, body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RejectCertificateTransferErrorBody]`
- **Error**: `RejectCertificateTransferErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `TransferAlreadyCompletedException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RejectCertificateTransferRequest` | `amazon_iot_core/models/reject_certificate_transfer_request.py` |
| `RejectCertificateTransferRequestDict` | `amazon_iot_core/models/reject_certificate_transfer_request.py` |
| `RejectCertificateTransferErrorBody` | `amazon_iot_core/errors/reject_certificate_transfer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `TransferAlreadyCompletedException` | `amazon_iot_core/models/transfer_already_completed_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

