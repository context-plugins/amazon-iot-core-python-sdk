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
from ..errors.create_thing_type_error import CreateThingTypeErrorBody, create_thing_type_error_mapper
from ..errors.delete_thing_type_error import DeleteThingTypeErrorBody, delete_thing_type_error_mapper
from ..errors.deprecate_thing_type_error import DeprecateThingTypeErrorBody, deprecate_thing_type_error_mapper
from ..errors.describe_thing_type_error import DescribeThingTypeErrorBody, describe_thing_type_error_mapper
from ..errors.list_thing_types_error import ListThingTypesErrorBody, list_thing_types_error_mapper
from ..errors.update_thing_type_error import UpdateThingTypeErrorBody, update_thing_type_error_mapper
from ..models.create_thing_type_response import CreateThingTypeResponse
from ..models.describe_thing_type_response import DescribeThingTypeResponse
from ..models.list_thing_types_response import ListThingTypesResponse
from ..models.thing_types_deprecate_request import ThingTypesDeprecateRequest, ThingTypesDeprecateRequestDict
from ..models.thing_types_request import ThingTypesRequest, ThingTypesRequestDict
from ..models.thing_types_request_update_thing_type import (
    ThingTypesRequestUpdateThingType,
    ThingTypesRequestUpdateThingTypeDict,
)
from ..server.server import Server


class ThingTypes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThingTypesWithRawResponse(client, server, auth)

    def create_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequest | ThingTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateThingTypeResponse:
        """Creates a new thing type. If this call is made multiple times using the same thing type name and
        configuration, the call will succeed. If this call is made with the same thing type name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateThingType
        action.

        Args:
            thing_type_name: The name of the thing type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_thing_type(thing_type_name, body=body, request_options=request_options)
        )

    def delete_thing_type(
        self, thing_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified thing type. You cannot delete a thing type if it has things associated with it. To
        delete a thing type, first mark it as deprecated by calling DeprecateThingType, then remove any associated
        things by calling UpdateThing to change the thing type on any associated thing, and finally use DeleteThingType
        to delete the thing type. Requires permission to access the DeleteThingType action.

        Args:
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_thing_type(thing_type_name, request_options=request_options))

    def deprecate_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deprecates a thing type. You can not associate new things with deprecated thing type. Requires permission to
        access the DeprecateThingType action.

        Args:
            thing_type_name: The name of the thing type to deprecate.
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
            self._with_raw_response.deprecate_thing_type(thing_type_name, body=body, request_options=request_options)
        )

    def describe_thing_type(
        self, thing_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeThingTypeResponse:
        """Gets information about the specified thing type. Requires permission to access the DescribeThingType action.

        Args:
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_thing_type(thing_type_name, request_options=request_options))

    def list_thing_types(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_type_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingTypesResponse:
        """Lists the existing thing types. Requires permission to access the ListThingTypes action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_thing_types(
                next_token=next_token,
                max_results=max_results,
                thing_type_name=thing_type_name,
                request_options=request_options,
            ),
        )

    def update_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequestUpdateThingType | ThingTypesRequestUpdateThingTypeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a thing type.

        Args:
            thing_type_name: The name of a thing type.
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
            self._with_raw_response.update_thing_type(thing_type_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ThingTypesWithRawResponse:
        return self._with_raw_response


class AsyncThingTypes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThingTypesWithRawResponse(client, server, auth)

    async def create_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequest | ThingTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateThingTypeResponse:
        """Creates a new thing type. If this call is made multiple times using the same thing type name and
        configuration, the call will succeed. If this call is made with the same thing type name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateThingType
        action.

        Args:
            thing_type_name: The name of the thing type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_thing_type(thing_type_name, body=body, request_options=request_options)
        )

    async def delete_thing_type(
        self, thing_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified thing type. You cannot delete a thing type if it has things associated with it. To
        delete a thing type, first mark it as deprecated by calling DeprecateThingType, then remove any associated
        things by calling UpdateThing to change the thing type on any associated thing, and finally use DeleteThingType
        to delete the thing type. Requires permission to access the DeleteThingType action.

        Args:
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_thing_type(thing_type_name, request_options=request_options))

    async def deprecate_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deprecates a thing type. You can not associate new things with deprecated thing type. Requires permission to
        access the DeprecateThingType action.

        Args:
            thing_type_name: The name of the thing type to deprecate.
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
            await self._with_raw_response.deprecate_thing_type(
                thing_type_name, body=body, request_options=request_options
            ),
        )

    async def describe_thing_type(
        self, thing_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeThingTypeResponse:
        """Gets information about the specified thing type. Requires permission to access the DescribeThingType action.

        Args:
            thing_type_name: The name of the thing type.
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
            await self._with_raw_response.describe_thing_type(thing_type_name, request_options=request_options)
        )

    async def list_thing_types(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_type_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingTypesResponse:
        """Lists the existing thing types. Requires permission to access the ListThingTypes action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_thing_types(
                next_token=next_token,
                max_results=max_results,
                thing_type_name=thing_type_name,
                request_options=request_options,
            ),
        )

    async def update_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequestUpdateThingType | ThingTypesRequestUpdateThingTypeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a thing type.

        Args:
            thing_type_name: The name of a thing type.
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
            await self._with_raw_response.update_thing_type(thing_type_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncThingTypesWithRawResponse:
        return self._with_raw_response


class ThingTypesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequest | ThingTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingTypeResponse, CreateThingTypeErrorBody]:
        """Creates a new thing type. If this call is made multiple times using the same thing type name and
        configuration, the call will succeed. If this call is made with the same thing type name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateThingType
        action.

        Args:
            thing_type_name: The name of the thing type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingTypesRequest | ThingTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateThingTypeResponse],
            error_mapper=create_thing_type_error_mapper,
            request_options=request_options,
        )

    def delete_thing_type(
        self, thing_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThingTypeErrorBody]:
        """Deletes the specified thing type. You cannot delete a thing type if it has things associated with it. To
        delete a thing type, first mark it as deprecated by calling DeprecateThingType, then remove any associated
        things by calling UpdateThing to change the thing type on any associated thing, and finally use DeleteThingType
        to delete the thing type. Requires permission to access the DeleteThingType action.

        Args:
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_thing_type_error_mapper,
            request_options=request_options,
        )

    def deprecate_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeprecateThingTypeErrorBody]:
        """Deprecates a thing type. You can not associate new things with deprecated thing type. Requires permission to
        access the DeprecateThingType action.

        Args:
            thing_type_name: The name of the thing type to deprecate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-types/{thingTypeName}/deprecate"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=deprecate_thing_type_error_mapper,
            request_options=request_options,
        )

    def describe_thing_type(
        self, thing_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingTypeResponse, DescribeThingTypeErrorBody]:
        """Gets information about the specified thing type. Requires permission to access the DescribeThingType action.

        Args:
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeThingTypeResponse],
            error_mapper=describe_thing_type_error_mapper,
            request_options=request_options,
        )

    def list_thing_types(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_type_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingTypesResponse, ListThingTypesErrorBody]:
        """Lists the existing thing types. Requires permission to access the ListThingTypes action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-types"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("thingTypeName", thing_type_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingTypesResponse],
            error_mapper=list_thing_types_error_mapper,
            request_options=request_options,
        )

    def update_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequestUpdateThingType | ThingTypesRequestUpdateThingTypeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingTypeErrorBody]:
        """Updates a thing type.

        Args:
            thing_type_name: The name of a thing type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingTypesRequestUpdateThingType | ThingTypesRequestUpdateThingTypeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_thing_type_error_mapper,
            request_options=request_options,
        )


class AsyncThingTypesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequest | ThingTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingTypeResponse, CreateThingTypeErrorBody]:
        """Creates a new thing type. If this call is made multiple times using the same thing type name and
        configuration, the call will succeed. If this call is made with the same thing type name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateThingType
        action.

        Args:
            thing_type_name: The name of the thing type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingTypesRequest | ThingTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateThingTypeResponse],
            error_mapper=create_thing_type_error_mapper,
            request_options=request_options,
        )

    async def delete_thing_type(
        self, thing_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThingTypeErrorBody]:
        """Deletes the specified thing type. You cannot delete a thing type if it has things associated with it. To
        delete a thing type, first mark it as deprecated by calling DeprecateThingType, then remove any associated
        things by calling UpdateThing to change the thing type on any associated thing, and finally use DeleteThingType
        to delete the thing type. Requires permission to access the DeleteThingType action.

        Args:
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_thing_type_error_mapper,
            request_options=request_options,
        )

    async def deprecate_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeprecateThingTypeErrorBody]:
        """Deprecates a thing type. You can not associate new things with deprecated thing type. Requires permission to
        access the DeprecateThingType action.

        Args:
            thing_type_name: The name of the thing type to deprecate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-types/{thingTypeName}/deprecate"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=deprecate_thing_type_error_mapper,
            request_options=request_options,
        )

    async def describe_thing_type(
        self, thing_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingTypeResponse, DescribeThingTypeErrorBody]:
        """Gets information about the specified thing type. Requires permission to access the DescribeThingType action.

        Args:
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeThingTypeResponse],
            error_mapper=describe_thing_type_error_mapper,
            request_options=request_options,
        )

    async def list_thing_types(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_type_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingTypesResponse, ListThingTypesErrorBody]:
        """Lists the existing thing types. Requires permission to access the ListThingTypes action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_type_name: The name of the thing type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-types"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("thingTypeName", thing_type_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingTypesResponse],
            error_mapper=list_thing_types_error_mapper,
            request_options=request_options,
        )

    async def update_thing_type(
        self,
        thing_type_name: str,
        *,
        body: ThingTypesRequestUpdateThingType | ThingTypesRequestUpdateThingTypeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingTypeErrorBody]:
        """Updates a thing type.

        Args:
            thing_type_name: The name of a thing type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/thing-types/{thingTypeName}"),
            path_params=[param[str]("thingTypeName", thing_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingTypesRequestUpdateThingType | ThingTypesRequestUpdateThingTypeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_thing_type_error_mapper,
            request_options=request_options,
        )
