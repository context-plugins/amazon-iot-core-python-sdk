from __future__ import annotations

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
from ..errors.test_authorization_error import TestAuthorizationErrorBody, test_authorization_error_mapper
from ..models.test_authorization_request import TestAuthorizationRequest, TestAuthorizationRequestDict
from ..models.test_authorization_response import TestAuthorizationResponse
from ..server.server import Server


class TestAuthorization:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TestAuthorizationWithRawResponse(client, server, auth)

    def test_authorization(
        self,
        *,
        client_id: str | None = None,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TestAuthorizationResponse:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway. Requires permission
        to access the TestAuthorization action.

        Args:
            client_id: The MQTT client ID.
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
            self._with_raw_response.test_authorization(client_id=client_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TestAuthorizationWithRawResponse:
        return self._with_raw_response


class AsyncTestAuthorization:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTestAuthorizationWithRawResponse(client, server, auth)

    async def test_authorization(
        self,
        *,
        client_id: str | None = None,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TestAuthorizationResponse:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway. Requires permission
        to access the TestAuthorization action.

        Args:
            client_id: The MQTT client ID.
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
            await self._with_raw_response.test_authorization(
                client_id=client_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTestAuthorizationWithRawResponse:
        return self._with_raw_response


class TestAuthorizationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def test_authorization(
        self,
        *,
        client_id: str | None = None,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TestAuthorizationResponse, TestAuthorizationErrorBody]:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway. Requires permission
        to access the TestAuthorization action.

        Args:
            client_id: The MQTT client ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/test-authorization"),
            query_params=[param[str | None]("clientId", client_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TestAuthorizationRequest | TestAuthorizationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TestAuthorizationResponse],
            error_mapper=test_authorization_error_mapper,
            request_options=request_options,
        )


class AsyncTestAuthorizationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def test_authorization(
        self,
        *,
        client_id: str | None = None,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TestAuthorizationResponse, TestAuthorizationErrorBody]:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway. Requires permission
        to access the TestAuthorization action.

        Args:
            client_id: The MQTT client ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/test-authorization"),
            query_params=[param[str | None]("clientId", client_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TestAuthorizationRequest | TestAuthorizationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TestAuthorizationResponse],
            error_mapper=test_authorization_error_mapper,
            request_options=request_options,
        )
