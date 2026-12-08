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
from ..errors.delete_v2_logging_level2_error import (
    DeleteV2LoggingLevel2ErrorBody,
    delete_v2_logging_level2_error_mapper,
)
from ..errors.list_v2_logging_levels2_error import ListV2LoggingLevels2ErrorBody, list_v2_logging_levels2_error_mapper
from ..errors.set_v2_logging_level2_error import SetV2LoggingLevel2ErrorBody, set_v2_logging_level2_error_mapper
from ..models.enums.target_type_variant_qipmwb import TargetTypeVariantQipmwbOrStr
from ..models.list_v2_logging_levels_response import ListV2LoggingLevelsResponse
from ..models.v2_logging_level_request import V2LoggingLevelRequest, V2LoggingLevelRequestDict
from ..server.server import Server


class V2LoggingLevel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = V2LoggingLevelWithRawResponse(client, server, auth)

    def delete_v2_logging_level2(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_v2_logging_level2(target_type, target_name, request_options=request_options)
        )

    def list_v2_logging_levels2(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListV2LoggingLevelsResponse:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException NotConfiguredException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | NotConfiguredException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_v2_logging_levels2(
                target_type=target_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def set_v2_logging_level2(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException LimitExceededException NotConfiguredException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | NotConfiguredException |
                LimitExceededException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.set_v2_logging_level2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> V2LoggingLevelWithRawResponse:
        return self._with_raw_response


class AsyncV2LoggingLevel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncV2LoggingLevelWithRawResponse(client, server, auth)

    async def delete_v2_logging_level2(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_v2_logging_level2(
                target_type, target_name, request_options=request_options
            ),
        )

    async def list_v2_logging_levels2(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListV2LoggingLevelsResponse:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException NotConfiguredException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | NotConfiguredException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_v2_logging_levels2(
                target_type=target_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def set_v2_logging_level2(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException LimitExceededException NotConfiguredException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | NotConfiguredException |
                LimitExceededException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.set_v2_logging_level2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncV2LoggingLevelWithRawResponse:
        return self._with_raw_response


class V2LoggingLevelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v2_logging_level2(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteV2LoggingLevel2ErrorBody]:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr]("targetType", target_type),
                param[str]("targetName", target_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_v2_logging_level2_error_mapper,
            request_options=request_options,
        )

    def list_v2_logging_levels2(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevels2ErrorBody]:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr | None]("targetType", target_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListV2LoggingLevelsResponse],
            error_mapper=list_v2_logging_levels2_error_mapper,
            request_options=request_options,
        )

    def set_v2_logging_level2(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingLevel2ErrorBody]:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingLevel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingLevelRequest | V2LoggingLevelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=set_v2_logging_level2_error_mapper,
            request_options=request_options,
        )


class AsyncV2LoggingLevelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v2_logging_level2(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteV2LoggingLevel2ErrorBody]:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr]("targetType", target_type),
                param[str]("targetName", target_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_v2_logging_level2_error_mapper,
            request_options=request_options,
        )

    async def list_v2_logging_levels2(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevels2ErrorBody]:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr | None]("targetType", target_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListV2LoggingLevelsResponse],
            error_mapper=list_v2_logging_levels2_error_mapper,
            request_options=request_options,
        )

    async def set_v2_logging_level2(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingLevel2ErrorBody]:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingLevel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingLevelRequest | V2LoggingLevelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=set_v2_logging_level2_error_mapper,
            request_options=request_options,
        )
