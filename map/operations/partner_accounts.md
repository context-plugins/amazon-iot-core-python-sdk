<!-- Generated file — do not edit; regenerated with the SDK. -->

# PartnerAccounts — operations

Accessor: `client.partner_accounts` · Source: `amazon_iot_core/apis/partner_accounts.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.partner_accounts.associate_aws_account_with_partner_account

- **Route**: `POST /partner-accounts`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_aws_account_with_partner_account(*, body: PartnerAccountsRequest | PartnerAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AssociateAwsAccountWithPartnerAccountResponse`
- **Returns (raw)**: `ApiResult[AssociateAwsAccountWithPartnerAccountResponse, AssociateAwsAccountWithPartnerAccountErrorBody]`
- **Error**: `AssociateAwsAccountWithPartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PartnerAccountsRequest` | `amazon_iot_core/models/partner_accounts_request.py` |
| `PartnerAccountsRequestDict` | `amazon_iot_core/models/partner_accounts_request.py` |
| `AssociateAwsAccountWithPartnerAccountResponse` | `amazon_iot_core/models/associate_aws_account_with_partner_account_response.py` |
| `AssociateAwsAccountWithPartnerAccountErrorBody` | `amazon_iot_core/errors/associate_aws_account_with_partner_account_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.partner_accounts.disassociate_aws_account_from_partner_account

- **Route**: `DELETE /partner-accounts/{PartnerAccountId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_aws_account_from_partner_account(partner_account_id: str, partner_type: PartnerTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `partner_account_id`, `partner_type`
- **Params**: `partner_account_id` — path `PartnerAccountId` · `partner_type` — query `partnerType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateAwsAccountFromPartnerAccountErrorBody]`
- **Error**: `DisassociateAwsAccountFromPartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PartnerTypeOrStr` | `amazon_iot_core/models/enums/partner_type.py` |
| `DisassociateAwsAccountFromPartnerAccountErrorBody` | `amazon_iot_core/errors/disassociate_aws_account_from_partner_account_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.partner_accounts.get_partner_account

- **Route**: `GET /partner-accounts/{PartnerAccountId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_partner_account(partner_account_id: str, partner_type: PartnerTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `partner_account_id`, `partner_type`
- **Params**: `partner_account_id` — path `PartnerAccountId` · `partner_type` — query `partnerType`
- **Returns (parsed)**: `GetPartnerAccountResponse`
- **Returns (raw)**: `ApiResult[GetPartnerAccountResponse, GetPartnerAccountErrorBody]`
- **Error**: `GetPartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PartnerTypeOrStr` | `amazon_iot_core/models/enums/partner_type.py` |
| `GetPartnerAccountResponse` | `amazon_iot_core/models/get_partner_account_response.py` |
| `GetPartnerAccountErrorBody` | `amazon_iot_core/errors/get_partner_account_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.partner_accounts.list_partner_accounts

- **Route**: `GET /partner-accounts`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_partner_accounts(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPartnerAccountsResponse`
- **Returns (raw)**: `ApiResult[ListPartnerAccountsResponse, ListPartnerAccountsErrorBody]`
- **Error**: `ListPartnerAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPartnerAccountsResponse` | `amazon_iot_core/models/list_partner_accounts_response.py` |
| `ListPartnerAccountsErrorBody` | `amazon_iot_core/errors/list_partner_accounts_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.partner_accounts.update_partner_account

- **Route**: `PATCH /partner-accounts/{PartnerAccountId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_partner_account(partner_account_id: str, partner_type: PartnerTypeOrStr, *, body: PartnerAccountsRequestUpdatePartnerAccount | PartnerAccountsRequestUpdatePartnerAccountDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `partner_account_id`, `partner_type`
- **Params**: `partner_account_id` — path `PartnerAccountId` · `partner_type` — query `partnerType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdatePartnerAccountErrorBody]`
- **Error**: `UpdatePartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PartnerTypeOrStr` | `amazon_iot_core/models/enums/partner_type.py` |
| `PartnerAccountsRequestUpdatePartnerAccount` | `amazon_iot_core/models/partner_accounts_request_update_partner_account.py` |
| `PartnerAccountsRequestUpdatePartnerAccountDict` | `amazon_iot_core/models/partner_accounts_request_update_partner_account.py` |
| `UpdatePartnerAccountErrorBody` | `amazon_iot_core/errors/update_partner_account_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

