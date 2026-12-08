from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.associate_aws_account_with_partner_account_error import (
    AssociateAwsAccountWithPartnerAccountErrorBody,
    associate_aws_account_with_partner_account_error_mapper,
)
from ..errors.disassociate_aws_account_from_partner_account_error import (
    DisassociateAwsAccountFromPartnerAccountErrorBody,
    disassociate_aws_account_from_partner_account_error_mapper,
)
from ..errors.get_partner_account_error import GetPartnerAccountErrorBody, get_partner_account_error_mapper
from ..errors.list_partner_accounts_error import ListPartnerAccountsErrorBody, list_partner_accounts_error_mapper
from ..errors.update_partner_account_error import UpdatePartnerAccountErrorBody, update_partner_account_error_mapper
from ..models.associate_aws_account_with_partner_account_response import AssociateAwsAccountWithPartnerAccountResponse
from ..models.enums.partner_type import PartnerTypeOrStr
from ..models.get_partner_account_response import GetPartnerAccountResponse
from ..models.list_partner_accounts_response import ListPartnerAccountsResponse
from ..models.partner_accounts_request import PartnerAccountsRequest, PartnerAccountsRequestDict
from ..models.partner_accounts_request_update_partner_account import (
    PartnerAccountsRequestUpdatePartnerAccount,
    PartnerAccountsRequestUpdatePartnerAccountDict,
)
from ..server.server import Server


class PartnerAccounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PartnerAccountsWithRawResponse(client, server, auth)

    def associate_aws_account_with_partner_account(
        self,
        *,
        body: PartnerAccountsRequest | PartnerAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateAwsAccountWithPartnerAccountResponse:
        """Associates a partner account with your AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_aws_account_with_partner_account(
                body=body, request_options=request_options
            ),
        )

    def disassociate_aws_account_from_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates your AWS account from a partner account. If PartnerAccountId and PartnerType are null,
        disassociates your AWS account from all partner accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_aws_account_from_partner_account(
                partner_account_id, partner_type, request_options=request_options
            ),
        )

    def get_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPartnerAccountResponse:
        """Gets information about a partner account. If PartnerAccountId and PartnerType are null, returns all partner
        accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_partner_account(
                partner_account_id, partner_type, request_options=request_options
            ),
        )

    def list_partner_accounts(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPartnerAccountsResponse:
        """Lists the partner accounts associated with your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_partner_accounts(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        body: PartnerAccountsRequestUpdatePartnerAccount | PartnerAccountsRequestUpdatePartnerAccountDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a partner account.

        Args:
            partner_account_id: The ID of the partner account to update.
            partner_type: The partner type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_partner_account(
                partner_account_id, partner_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PartnerAccountsWithRawResponse:
        return self._with_raw_response


class AsyncPartnerAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPartnerAccountsWithRawResponse(client, server, auth)

    async def associate_aws_account_with_partner_account(
        self,
        *,
        body: PartnerAccountsRequest | PartnerAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateAwsAccountWithPartnerAccountResponse:
        """Associates a partner account with your AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_aws_account_with_partner_account(
                body=body, request_options=request_options
            ),
        )

    async def disassociate_aws_account_from_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates your AWS account from a partner account. If PartnerAccountId and PartnerType are null,
        disassociates your AWS account from all partner accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_aws_account_from_partner_account(
                partner_account_id, partner_type, request_options=request_options
            ),
        )

    async def get_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPartnerAccountResponse:
        """Gets information about a partner account. If PartnerAccountId and PartnerType are null, returns all partner
        accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_partner_account(
                partner_account_id, partner_type, request_options=request_options
            ),
        )

    async def list_partner_accounts(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPartnerAccountsResponse:
        """Lists the partner accounts associated with your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_partner_accounts(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        body: PartnerAccountsRequestUpdatePartnerAccount | PartnerAccountsRequestUpdatePartnerAccountDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a partner account.

        Args:
            partner_account_id: The ID of the partner account to update.
            partner_type: The partner type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_partner_account(
                partner_account_id, partner_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPartnerAccountsWithRawResponse:
        return self._with_raw_response


class PartnerAccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_aws_account_with_partner_account(
        self,
        *,
        body: PartnerAccountsRequest | PartnerAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAwsAccountWithPartnerAccountResponse, AssociateAwsAccountWithPartnerAccountErrorBody]:
        """Associates a partner account with your AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/partner-accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PartnerAccountsRequest | PartnerAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateAwsAccountWithPartnerAccountResponse],
            error_mapper=associate_aws_account_with_partner_account_error_mapper,
            request_options=request_options,
        )

    def disassociate_aws_account_from_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAwsAccountFromPartnerAccountErrorBody]:
        """Disassociates your AWS account from a partner account. If PartnerAccountId and PartnerType are null,
        disassociates your AWS account from all partner accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/partner-accounts/{PartnerAccountId}"),
            path_params=[param[str]("PartnerAccountId", partner_account_id)],
            query_params=[param[PartnerTypeOrStr]("partnerType", partner_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_aws_account_from_partner_account_error_mapper,
            request_options=request_options,
        )

    def get_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPartnerAccountResponse, GetPartnerAccountErrorBody]:
        """Gets information about a partner account. If PartnerAccountId and PartnerType are null, returns all partner
        accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/partner-accounts/{PartnerAccountId}"),
            path_params=[param[str]("PartnerAccountId", partner_account_id)],
            query_params=[param[PartnerTypeOrStr]("partnerType", partner_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPartnerAccountResponse],
            error_mapper=get_partner_account_error_mapper,
            request_options=request_options,
        )

    def list_partner_accounts(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPartnerAccountsResponse, ListPartnerAccountsErrorBody]:
        """Lists the partner accounts associated with your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/partner-accounts"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPartnerAccountsResponse],
            error_mapper=list_partner_accounts_error_mapper,
            request_options=request_options,
        )

    def update_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        body: PartnerAccountsRequestUpdatePartnerAccount | PartnerAccountsRequestUpdatePartnerAccountDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePartnerAccountErrorBody]:
        """Updates properties of a partner account.

        Args:
            partner_account_id: The ID of the partner account to update.
            partner_type: The partner type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/partner-accounts/{PartnerAccountId}"),
            path_params=[param[str]("PartnerAccountId", partner_account_id)],
            query_params=[param[PartnerTypeOrStr]("partnerType", partner_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PartnerAccountsRequestUpdatePartnerAccount | PartnerAccountsRequestUpdatePartnerAccountDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_partner_account_error_mapper,
            request_options=request_options,
        )


class AsyncPartnerAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_aws_account_with_partner_account(
        self,
        *,
        body: PartnerAccountsRequest | PartnerAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAwsAccountWithPartnerAccountResponse, AssociateAwsAccountWithPartnerAccountErrorBody]:
        """Associates a partner account with your AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/partner-accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PartnerAccountsRequest | PartnerAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateAwsAccountWithPartnerAccountResponse],
            error_mapper=associate_aws_account_with_partner_account_error_mapper,
            request_options=request_options,
        )

    async def disassociate_aws_account_from_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAwsAccountFromPartnerAccountErrorBody]:
        """Disassociates your AWS account from a partner account. If PartnerAccountId and PartnerType are null,
        disassociates your AWS account from all partner accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/partner-accounts/{PartnerAccountId}"),
            path_params=[param[str]("PartnerAccountId", partner_account_id)],
            query_params=[param[PartnerTypeOrStr]("partnerType", partner_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_aws_account_from_partner_account_error_mapper,
            request_options=request_options,
        )

    async def get_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPartnerAccountResponse, GetPartnerAccountErrorBody]:
        """Gets information about a partner account. If PartnerAccountId and PartnerType are null, returns all partner
        accounts.

        Args:
            partner_account_id: The partner account ID to disassociate from the AWS account.
            partner_type: The partner type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/partner-accounts/{PartnerAccountId}"),
            path_params=[param[str]("PartnerAccountId", partner_account_id)],
            query_params=[param[PartnerTypeOrStr]("partnerType", partner_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPartnerAccountResponse],
            error_mapper=get_partner_account_error_mapper,
            request_options=request_options,
        )

    async def list_partner_accounts(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPartnerAccountsResponse, ListPartnerAccountsErrorBody]:
        """Lists the partner accounts associated with your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/partner-accounts"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPartnerAccountsResponse],
            error_mapper=list_partner_accounts_error_mapper,
            request_options=request_options,
        )

    async def update_partner_account(
        self,
        partner_account_id: str,
        partner_type: PartnerTypeOrStr,
        *,
        body: PartnerAccountsRequestUpdatePartnerAccount | PartnerAccountsRequestUpdatePartnerAccountDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePartnerAccountErrorBody]:
        """Updates properties of a partner account.

        Args:
            partner_account_id: The ID of the partner account to update.
            partner_type: The partner type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/partner-accounts/{PartnerAccountId}"),
            path_params=[param[str]("PartnerAccountId", partner_account_id)],
            query_params=[param[PartnerTypeOrStr]("partnerType", partner_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PartnerAccountsRequestUpdatePartnerAccount | PartnerAccountsRequestUpdatePartnerAccountDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_partner_account_error_mapper,
            request_options=request_options,
        )
