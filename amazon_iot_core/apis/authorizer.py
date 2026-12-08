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
from ..errors.create_authorizer_error import CreateAuthorizerErrorBody, create_authorizer_error_mapper
from ..errors.delete_authorizer_error import DeleteAuthorizerErrorBody, delete_authorizer_error_mapper
from ..errors.describe_authorizer_error import DescribeAuthorizerErrorBody, describe_authorizer_error_mapper
from ..errors.list_authorizers_error import ListAuthorizersErrorBody, list_authorizers_error_mapper
from ..errors.test_invoke_authorizer_error import TestInvokeAuthorizerErrorBody, test_invoke_authorizer_error_mapper
from ..errors.update_authorizer_error import UpdateAuthorizerErrorBody, update_authorizer_error_mapper
from ..models.authorizer_request import AuthorizerRequest, AuthorizerRequestDict
from ..models.authorizer_request_update_authorizer import (
    AuthorizerRequestUpdateAuthorizer,
    AuthorizerRequestUpdateAuthorizerDict,
)
from ..models.authorizer_test_request import AuthorizerTestRequest, AuthorizerTestRequestDict
from ..models.create_authorizer_response import CreateAuthorizerResponse
from ..models.describe_authorizer_response import DescribeAuthorizerResponse
from ..models.enums.status_list_authorizers import StatusListAuthorizersOrStr
from ..models.list_authorizers_response import ListAuthorizersResponse
from ..models.test_invoke_authorizer_response import TestInvokeAuthorizerResponse
from ..models.update_authorizer_response import UpdateAuthorizerResponse
from ..server.server import Server


class Authorizer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuthorizerWithRawResponse(client, server, auth)

    def create_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequest | AuthorizerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAuthorizerResponse:
        """Creates an authorizer. Requires permission to access the CreateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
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
            self._with_raw_response.create_authorizer(authorizer_name, body=body, request_options=request_options)
        )

    def delete_authorizer(
        self, authorizer_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an authorizer. Requires permission to access the DeleteAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_authorizer(authorizer_name, request_options=request_options))

    def describe_authorizer(
        self, authorizer_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeAuthorizerResponse:
        """Describes an authorizer. Requires permission to access the DescribeAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_authorizer(authorizer_name, request_options=request_options))

    def list_authorizers(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuthorizersResponse:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_authorizers(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                status=status,
                request_options=request_options,
            ),
        )

    def test_invoke_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerTestRequest | AuthorizerTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TestInvokeAuthorizerResponse:
        """Tests a custom authorization behavior by invoking a specified custom authorizer. Use this to test and debug
        the custom authorization behavior of devices that connect to the IoT device gateway. Requires permission to
        access the TestInvokeAuthorizer action.

        Args:
            authorizer_name: The custom authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; InvalidResponseException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | InternalFailureException
                | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.test_invoke_authorizer(authorizer_name, body=body, request_options=request_options)
        )

    def update_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAuthorizerResponse:
        """Updates an authorizer. Requires permission to access the UpdateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_authorizer(authorizer_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AuthorizerWithRawResponse:
        return self._with_raw_response


class AsyncAuthorizer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuthorizerWithRawResponse(client, server, auth)

    async def create_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequest | AuthorizerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAuthorizerResponse:
        """Creates an authorizer. Requires permission to access the CreateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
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
            await self._with_raw_response.create_authorizer(authorizer_name, body=body, request_options=request_options)
        )

    async def delete_authorizer(
        self, authorizer_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an authorizer. Requires permission to access the DeleteAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_authorizer(authorizer_name, request_options=request_options))

    async def describe_authorizer(
        self, authorizer_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeAuthorizerResponse:
        """Describes an authorizer. Requires permission to access the DescribeAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to describe.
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
            await self._with_raw_response.describe_authorizer(authorizer_name, request_options=request_options)
        )

    async def list_authorizers(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuthorizersResponse:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_authorizers(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                status=status,
                request_options=request_options,
            ),
        )

    async def test_invoke_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerTestRequest | AuthorizerTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TestInvokeAuthorizerResponse:
        """Tests a custom authorization behavior by invoking a specified custom authorizer. Use this to test and debug
        the custom authorization behavior of devices that connect to the IoT device gateway. Requires permission to
        access the TestInvokeAuthorizer action.

        Args:
            authorizer_name: The custom authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; InvalidResponseException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | InternalFailureException
                | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.test_invoke_authorizer(
                authorizer_name, body=body, request_options=request_options
            ),
        )

    async def update_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAuthorizerResponse:
        """Updates an authorizer. Requires permission to access the UpdateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_authorizer(authorizer_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAuthorizerWithRawResponse:
        return self._with_raw_response


class AuthorizerWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequest | AuthorizerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAuthorizerResponse, CreateAuthorizerErrorBody]:
        """Creates an authorizer. Requires permission to access the CreateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuthorizerRequest | AuthorizerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAuthorizerResponse],
            error_mapper=create_authorizer_error_mapper,
            request_options=request_options,
        )

    def delete_authorizer(
        self, authorizer_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAuthorizerErrorBody]:
        """Deletes an authorizer. Requires permission to access the DeleteAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_authorizer_error_mapper,
            request_options=request_options,
        )

    def describe_authorizer(
        self, authorizer_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuthorizerResponse, DescribeAuthorizerErrorBody]:
        """Describes an authorizer. Requires permission to access the DescribeAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAuthorizerResponse],
            error_mapper=describe_authorizer_error_mapper,
            request_options=request_options,
        )

    def list_authorizers(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuthorizersResponse, ListAuthorizersErrorBody]:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/authorizers"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[StatusListAuthorizersOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuthorizersResponse],
            error_mapper=list_authorizers_error_mapper,
            request_options=request_options,
        )

    def test_invoke_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerTestRequest | AuthorizerTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]:
        """Tests a custom authorization behavior by invoking a specified custom authorizer. Use this to test and debug
        the custom authorization behavior of devices that connect to the IoT device gateway. Requires permission to
        access the TestInvokeAuthorizer action.

        Args:
            authorizer_name: The custom authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/authorizer/{authorizerName}/test"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuthorizerTestRequest | AuthorizerTestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TestInvokeAuthorizerResponse],
            error_mapper=test_invoke_authorizer_error_mapper,
            request_options=request_options,
        )

    def update_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerErrorBody]:
        """Updates an authorizer. Requires permission to access the UpdateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAuthorizerResponse],
            error_mapper=update_authorizer_error_mapper,
            request_options=request_options,
        )


class AsyncAuthorizerWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequest | AuthorizerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAuthorizerResponse, CreateAuthorizerErrorBody]:
        """Creates an authorizer. Requires permission to access the CreateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuthorizerRequest | AuthorizerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAuthorizerResponse],
            error_mapper=create_authorizer_error_mapper,
            request_options=request_options,
        )

    async def delete_authorizer(
        self, authorizer_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAuthorizerErrorBody]:
        """Deletes an authorizer. Requires permission to access the DeleteAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_authorizer_error_mapper,
            request_options=request_options,
        )

    async def describe_authorizer(
        self, authorizer_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuthorizerResponse, DescribeAuthorizerErrorBody]:
        """Describes an authorizer. Requires permission to access the DescribeAuthorizer action.

        Args:
            authorizer_name: The name of the authorizer to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAuthorizerResponse],
            error_mapper=describe_authorizer_error_mapper,
            request_options=request_options,
        )

    async def list_authorizers(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuthorizersResponse, ListAuthorizersErrorBody]:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/authorizers"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[StatusListAuthorizersOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuthorizersResponse],
            error_mapper=list_authorizers_error_mapper,
            request_options=request_options,
        )

    async def test_invoke_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerTestRequest | AuthorizerTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]:
        """Tests a custom authorization behavior by invoking a specified custom authorizer. Use this to test and debug
        the custom authorization behavior of devices that connect to the IoT device gateway. Requires permission to
        access the TestInvokeAuthorizer action.

        Args:
            authorizer_name: The custom authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/authorizer/{authorizerName}/test"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuthorizerTestRequest | AuthorizerTestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TestInvokeAuthorizerResponse],
            error_mapper=test_invoke_authorizer_error_mapper,
            request_options=request_options,
        )

    async def update_authorizer(
        self,
        authorizer_name: str,
        *,
        body: AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerErrorBody]:
        """Updates an authorizer. Requires permission to access the UpdateAuthorizer action.

        Args:
            authorizer_name: The authorizer name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/authorizer/{authorizerName}"),
            path_params=[param[str]("authorizerName", authorizer_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAuthorizerResponse],
            error_mapper=update_authorizer_error_mapper,
            request_options=request_options,
        )
