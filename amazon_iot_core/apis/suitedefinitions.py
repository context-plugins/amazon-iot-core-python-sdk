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
from ..errors.create_suite_definition_error import CreateSuiteDefinitionErrorBody, create_suite_definition_error_mapper
from ..errors.delete_suite_definition_error import DeleteSuiteDefinitionErrorBody, delete_suite_definition_error_mapper
from ..errors.get_suite_definition_error import GetSuiteDefinitionErrorBody, get_suite_definition_error_mapper
from ..errors.list_suite_definitions_error import ListSuiteDefinitionsErrorBody, list_suite_definitions_error_mapper
from ..errors.update_suite_definition_error import UpdateSuiteDefinitionErrorBody, update_suite_definition_error_mapper
from ..models.create_suite_definition_response import CreateSuiteDefinitionResponse
from ..models.get_suite_definition_response import GetSuiteDefinitionResponse
from ..models.list_suite_definitions_response import ListSuiteDefinitionsResponse
from ..models.suite_definitions_request import SuiteDefinitionsRequest, SuiteDefinitionsRequestDict
from ..models.suite_definitions_request_update_suite_definition import (
    SuiteDefinitionsRequestUpdateSuiteDefinition,
    SuiteDefinitionsRequestUpdateSuiteDefinitionDict,
)
from ..models.update_suite_definition_response import UpdateSuiteDefinitionResponse
from ..server.server import Server


class Suitedefinitions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SuitedefinitionsWithRawResponse(client, server, auth)

    def create_suite_definition(
        self,
        *,
        body: SuiteDefinitionsRequest | SuiteDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSuiteDefinitionResponse:
        """Creates a Device Advisor test suite. Requires permission to access the CreateSuiteDefinition action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_suite_definition(body=body, request_options=request_options))

    def delete_suite_definition(
        self, suite_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a Device Advisor test suite. Requires permission to access the DeleteSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_suite_definition(suite_definition_id, request_options=request_options)
        )

    def get_suite_definition(
        self,
        suite_definition_id: str,
        *,
        suite_definition_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSuiteDefinitionResponse:
        """Gets information about a Device Advisor test suite. Requires permission to access the GetSuiteDefinition
        action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to get.
            suite_definition_version: Suite definition version of the test suite to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_suite_definition(
                suite_definition_id, suite_definition_version=suite_definition_version, request_options=request_options
            ),
        )

    def list_suite_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSuiteDefinitionsResponse:
        """Lists the Device Advisor test suites you have created. Requires permission to access the ListSuiteDefinitions
        action.

        Args:
            max_results: The maximum number of results to return at once.
            next_token: A token used to get the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_suite_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_suite_definition(
        self,
        suite_definition_id: str,
        *,
        body: (
            SuiteDefinitionsRequestUpdateSuiteDefinition | SuiteDefinitionsRequestUpdateSuiteDefinitionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSuiteDefinitionResponse:
        """Updates a Device Advisor test suite. Requires permission to access the UpdateSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_suite_definition(
                suite_definition_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SuitedefinitionsWithRawResponse:
        return self._with_raw_response


class AsyncSuitedefinitions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSuitedefinitionsWithRawResponse(client, server, auth)

    async def create_suite_definition(
        self,
        *,
        body: SuiteDefinitionsRequest | SuiteDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSuiteDefinitionResponse:
        """Creates a Device Advisor test suite. Requires permission to access the CreateSuiteDefinition action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_suite_definition(body=body, request_options=request_options))

    async def delete_suite_definition(
        self, suite_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a Device Advisor test suite. Requires permission to access the DeleteSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_suite_definition(suite_definition_id, request_options=request_options)
        )

    async def get_suite_definition(
        self,
        suite_definition_id: str,
        *,
        suite_definition_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSuiteDefinitionResponse:
        """Gets information about a Device Advisor test suite. Requires permission to access the GetSuiteDefinition
        action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to get.
            suite_definition_version: Suite definition version of the test suite to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_suite_definition(
                suite_definition_id, suite_definition_version=suite_definition_version, request_options=request_options
            ),
        )

    async def list_suite_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSuiteDefinitionsResponse:
        """Lists the Device Advisor test suites you have created. Requires permission to access the ListSuiteDefinitions
        action.

        Args:
            max_results: The maximum number of results to return at once.
            next_token: A token used to get the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_suite_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_suite_definition(
        self,
        suite_definition_id: str,
        *,
        body: (
            SuiteDefinitionsRequestUpdateSuiteDefinition | SuiteDefinitionsRequestUpdateSuiteDefinitionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSuiteDefinitionResponse:
        """Updates a Device Advisor test suite. Requires permission to access the UpdateSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_suite_definition(
                suite_definition_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSuitedefinitionsWithRawResponse:
        return self._with_raw_response


class SuitedefinitionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_suite_definition(
        self,
        *,
        body: SuiteDefinitionsRequest | SuiteDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSuiteDefinitionResponse, CreateSuiteDefinitionErrorBody]:
        """Creates a Device Advisor test suite. Requires permission to access the CreateSuiteDefinition action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/suiteDefinitions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SuiteDefinitionsRequest | SuiteDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSuiteDefinitionResponse],
            error_mapper=create_suite_definition_error_mapper,
            request_options=request_options,
        )

    def delete_suite_definition(
        self, suite_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSuiteDefinitionErrorBody]:
        """Deletes a Device Advisor test suite. Requires permission to access the DeleteSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_suite_definition_error_mapper,
            request_options=request_options,
        )

    def get_suite_definition(
        self,
        suite_definition_id: str,
        *,
        suite_definition_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSuiteDefinitionResponse, GetSuiteDefinitionErrorBody]:
        """Gets information about a Device Advisor test suite. Requires permission to access the GetSuiteDefinition
        action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to get.
            suite_definition_version: Suite definition version of the test suite to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            query_params=[param[str | None]("suiteDefinitionVersion", suite_definition_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSuiteDefinitionResponse],
            error_mapper=get_suite_definition_error_mapper,
            request_options=request_options,
        )

    def list_suite_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSuiteDefinitionsResponse, ListSuiteDefinitionsErrorBody]:
        """Lists the Device Advisor test suites you have created. Requires permission to access the ListSuiteDefinitions
        action.

        Args:
            max_results: The maximum number of results to return at once.
            next_token: A token used to get the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSuiteDefinitionsResponse],
            error_mapper=list_suite_definitions_error_mapper,
            request_options=request_options,
        )

    def update_suite_definition(
        self,
        suite_definition_id: str,
        *,
        body: (
            SuiteDefinitionsRequestUpdateSuiteDefinition | SuiteDefinitionsRequestUpdateSuiteDefinitionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSuiteDefinitionResponse, UpdateSuiteDefinitionErrorBody]:
        """Updates a Device Advisor test suite. Requires permission to access the UpdateSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SuiteDefinitionsRequestUpdateSuiteDefinition | SuiteDefinitionsRequestUpdateSuiteDefinitionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSuiteDefinitionResponse],
            error_mapper=update_suite_definition_error_mapper,
            request_options=request_options,
        )


class AsyncSuitedefinitionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_suite_definition(
        self,
        *,
        body: SuiteDefinitionsRequest | SuiteDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSuiteDefinitionResponse, CreateSuiteDefinitionErrorBody]:
        """Creates a Device Advisor test suite. Requires permission to access the CreateSuiteDefinition action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/suiteDefinitions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SuiteDefinitionsRequest | SuiteDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSuiteDefinitionResponse],
            error_mapper=create_suite_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_suite_definition(
        self, suite_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSuiteDefinitionErrorBody]:
        """Deletes a Device Advisor test suite. Requires permission to access the DeleteSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_suite_definition_error_mapper,
            request_options=request_options,
        )

    async def get_suite_definition(
        self,
        suite_definition_id: str,
        *,
        suite_definition_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSuiteDefinitionResponse, GetSuiteDefinitionErrorBody]:
        """Gets information about a Device Advisor test suite. Requires permission to access the GetSuiteDefinition
        action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to get.
            suite_definition_version: Suite definition version of the test suite to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            query_params=[param[str | None]("suiteDefinitionVersion", suite_definition_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSuiteDefinitionResponse],
            error_mapper=get_suite_definition_error_mapper,
            request_options=request_options,
        )

    async def list_suite_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSuiteDefinitionsResponse, ListSuiteDefinitionsErrorBody]:
        """Lists the Device Advisor test suites you have created. Requires permission to access the ListSuiteDefinitions
        action.

        Args:
            max_results: The maximum number of results to return at once.
            next_token: A token used to get the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSuiteDefinitionsResponse],
            error_mapper=list_suite_definitions_error_mapper,
            request_options=request_options,
        )

    async def update_suite_definition(
        self,
        suite_definition_id: str,
        *,
        body: (
            SuiteDefinitionsRequestUpdateSuiteDefinition | SuiteDefinitionsRequestUpdateSuiteDefinitionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSuiteDefinitionResponse, UpdateSuiteDefinitionErrorBody]:
        """Updates a Device Advisor test suite. Requires permission to access the UpdateSuiteDefinition action.

        Args:
            suite_definition_id: Suite definition ID of the test suite to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SuiteDefinitionsRequestUpdateSuiteDefinition | SuiteDefinitionsRequestUpdateSuiteDefinitionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSuiteDefinitionResponse],
            error_mapper=update_suite_definition_error_mapper,
            request_options=request_options,
        )
