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
from ..errors.create_role_alias_error import CreateRoleAliasErrorBody, create_role_alias_error_mapper
from ..errors.delete_role_alias_error import DeleteRoleAliasErrorBody, delete_role_alias_error_mapper
from ..errors.describe_role_alias_error import DescribeRoleAliasErrorBody, describe_role_alias_error_mapper
from ..errors.list_role_aliases_error import ListRoleAliasesErrorBody, list_role_aliases_error_mapper
from ..errors.update_role_alias_error import UpdateRoleAliasErrorBody, update_role_alias_error_mapper
from ..models.create_role_alias_response import CreateRoleAliasResponse
from ..models.describe_role_alias_response import DescribeRoleAliasResponse
from ..models.list_role_aliases_response import ListRoleAliasesResponse
from ..models.role_aliases_request import RoleAliasesRequest, RoleAliasesRequestDict
from ..models.role_aliases_request_update_role_alias import (
    RoleAliasesRequestUpdateRoleAlias,
    RoleAliasesRequestUpdateRoleAliasDict,
)
from ..models.update_role_alias_response import UpdateRoleAliasResponse
from ..server.server import Server


class RoleAliases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RoleAliasesWithRawResponse(client, server, auth)

    def create_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequest | RoleAliasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRoleAliasResponse:
        """Creates a role alias. Requires permission to access the CreateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias that points to a role ARN. This allows you to change the role without having to
                update the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_role_alias(role_alias, body=body, request_options=request_options))

    def delete_role_alias(
        self, role_alias: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a role alias Requires permission to access the DeleteRoleAlias action.

        Args:
            role_alias: The role alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_role_alias(role_alias, request_options=request_options))

    def describe_role_alias(
        self, role_alias: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeRoleAliasResponse:
        """Describes a role alias. Requires permission to access the DescribeRoleAlias action.

        Args:
            role_alias: The role alias to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_role_alias(role_alias, request_options=request_options))

    def list_role_aliases(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRoleAliasesResponse:
        """Lists the role aliases registered in your account. Requires permission to access the ListRoleAliases action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of role aliases in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_role_aliases(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    def update_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRoleAliasResponse:
        """Updates a role alias. Requires permission to access the UpdateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.update_role_alias(role_alias, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RoleAliasesWithRawResponse:
        return self._with_raw_response


class AsyncRoleAliases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRoleAliasesWithRawResponse(client, server, auth)

    async def create_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequest | RoleAliasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRoleAliasResponse:
        """Creates a role alias. Requires permission to access the CreateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias that points to a role ARN. This allows you to change the role without having to
                update the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_role_alias(role_alias, body=body, request_options=request_options)
        )

    async def delete_role_alias(
        self, role_alias: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a role alias Requires permission to access the DeleteRoleAlias action.

        Args:
            role_alias: The role alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_role_alias(role_alias, request_options=request_options))

    async def describe_role_alias(
        self, role_alias: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeRoleAliasResponse:
        """Describes a role alias. Requires permission to access the DescribeRoleAlias action.

        Args:
            role_alias: The role alias to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.describe_role_alias(role_alias, request_options=request_options))

    async def list_role_aliases(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRoleAliasesResponse:
        """Lists the role aliases registered in your account. Requires permission to access the ListRoleAliases action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of role aliases in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_role_aliases(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    async def update_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRoleAliasResponse:
        """Updates a role alias. Requires permission to access the UpdateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_role_alias(role_alias, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRoleAliasesWithRawResponse:
        return self._with_raw_response


class RoleAliasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequest | RoleAliasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoleAliasResponse, CreateRoleAliasErrorBody]:
        """Creates a role alias. Requires permission to access the CreateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias that points to a role ARN. This allows you to change the role without having to
                update the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleAliasesRequest | RoleAliasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRoleAliasResponse],
            error_mapper=create_role_alias_error_mapper,
            request_options=request_options,
        )

    def delete_role_alias(
        self, role_alias: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRoleAliasErrorBody]:
        """Deletes a role alias Requires permission to access the DeleteRoleAlias action.

        Args:
            role_alias: The role alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_role_alias_error_mapper,
            request_options=request_options,
        )

    def describe_role_alias(
        self, role_alias: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRoleAliasResponse, DescribeRoleAliasErrorBody]:
        """Describes a role alias. Requires permission to access the DescribeRoleAlias action.

        Args:
            role_alias: The role alias to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeRoleAliasResponse],
            error_mapper=describe_role_alias_error_mapper,
            request_options=request_options,
        )

    def list_role_aliases(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoleAliasesResponse, ListRoleAliasesErrorBody]:
        """Lists the role aliases registered in your account. Requires permission to access the ListRoleAliases action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of role aliases in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/role-aliases"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRoleAliasesResponse],
            error_mapper=list_role_aliases_error_mapper,
            request_options=request_options,
        )

    def update_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRoleAliasResponse, UpdateRoleAliasErrorBody]:
        """Updates a role alias. Requires permission to access the UpdateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRoleAliasResponse],
            error_mapper=update_role_alias_error_mapper,
            request_options=request_options,
        )


class AsyncRoleAliasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequest | RoleAliasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoleAliasResponse, CreateRoleAliasErrorBody]:
        """Creates a role alias. Requires permission to access the CreateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias that points to a role ARN. This allows you to change the role without having to
                update the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleAliasesRequest | RoleAliasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRoleAliasResponse],
            error_mapper=create_role_alias_error_mapper,
            request_options=request_options,
        )

    async def delete_role_alias(
        self, role_alias: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRoleAliasErrorBody]:
        """Deletes a role alias Requires permission to access the DeleteRoleAlias action.

        Args:
            role_alias: The role alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_role_alias_error_mapper,
            request_options=request_options,
        )

    async def describe_role_alias(
        self, role_alias: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRoleAliasResponse, DescribeRoleAliasErrorBody]:
        """Describes a role alias. Requires permission to access the DescribeRoleAlias action.

        Args:
            role_alias: The role alias to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeRoleAliasResponse],
            error_mapper=describe_role_alias_error_mapper,
            request_options=request_options,
        )

    async def list_role_aliases(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoleAliasesResponse, ListRoleAliasesErrorBody]:
        """Lists the role aliases registered in your account. Requires permission to access the ListRoleAliases action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of role aliases in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/role-aliases"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRoleAliasesResponse],
            error_mapper=list_role_aliases_error_mapper,
            request_options=request_options,
        )

    async def update_role_alias(
        self,
        role_alias: str,
        *,
        body: RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRoleAliasResponse, UpdateRoleAliasErrorBody]:
        """Updates a role alias. Requires permission to access the UpdateRoleAlias action. The value of
        credentialDurationSeconds must be less than or equal to the maximum session duration of the IAM role that the
        role alias references. For more information, see Modifying a role maximum session duration (Amazon Web Services
        API) from the Amazon Web Services Identity and Access Management User Guide.

        Args:
            role_alias: The role alias to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/role-aliases/{roleAlias}"),
            path_params=[param[str]("roleAlias", role_alias)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRoleAliasResponse],
            error_mapper=update_role_alias_error_mapper,
            request_options=request_options,
        )
