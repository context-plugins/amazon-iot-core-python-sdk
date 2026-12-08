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
from ..errors.create_package_error import CreatePackageErrorBody, create_package_error_mapper
from ..errors.delete_package_error import DeletePackageErrorBody, delete_package_error_mapper
from ..errors.get_package_error import GetPackageErrorBody, get_package_error_mapper
from ..errors.list_packages_error import ListPackagesErrorBody, list_packages_error_mapper
from ..errors.update_package_error import UpdatePackageErrorBody, update_package_error_mapper
from ..models.create_package_response import CreatePackageResponse
from ..models.get_package_response import GetPackageResponse
from ..models.list_packages_response import ListPackagesResponse
from ..models.packages_request import PackagesRequest, PackagesRequestDict
from ..models.packages_request_update_package import PackagesRequestUpdatePackage, PackagesRequestUpdatePackageDict
from ..server.server import Server


class Packages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PackagesWithRawResponse(client, server, auth)

    def create_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequest | PackagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePackageResponse:
        """Creates an IoT software package that can be deployed to your fleet. Requires permission to access the
        CreatePackage and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the new software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ServiceQuotaExceededException |
                ConflictException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_package(
                package_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    def delete_package(
        self, package_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specific version from a software package. Note: All package versions must be deleted before
        deleting the software package. Requires permission to access the DeletePackageVersion action.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_package(
                package_name, client_token=client_token, request_options=request_options
            ),
        )

    def get_package(
        self, package_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPackageResponse:
        """Gets information about the specified software package. Requires permission to access the GetPackage action.

        Args:
            package_name: The name of the target software package.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_package(package_name, request_options=request_options))

    def list_packages(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackagesResponse:
        """Lists the software packages associated to the account. Requires permission to access the ListPackages action.

        Args:
            max_results: The maximum number of results returned at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_packages(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequestUpdatePackage | PackagesRequestUpdatePackageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the supported fields for a specific software package. Requires permission to access the UpdatePackage
        and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_package(
                package_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PackagesWithRawResponse:
        return self._with_raw_response


class AsyncPackages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPackagesWithRawResponse(client, server, auth)

    async def create_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequest | PackagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePackageResponse:
        """Creates an IoT software package that can be deployed to your fleet. Requires permission to access the
        CreatePackage and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the new software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ServiceQuotaExceededException |
                ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_package(
                package_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    async def delete_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specific version from a software package. Note: All package versions must be deleted before
        deleting the software package. Requires permission to access the DeletePackageVersion action.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_package(
                package_name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_package(
        self, package_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPackageResponse:
        """Gets information about the specified software package. Requires permission to access the GetPackage action.

        Args:
            package_name: The name of the target software package.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_package(package_name, request_options=request_options))

    async def list_packages(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackagesResponse:
        """Lists the software packages associated to the account. Requires permission to access the ListPackages action.

        Args:
            max_results: The maximum number of results returned at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_packages(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequestUpdatePackage | PackagesRequestUpdatePackageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the supported fields for a specific software package. Requires permission to access the UpdatePackage
        and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_package(
                package_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPackagesWithRawResponse:
        return self._with_raw_response


class PackagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequest | PackagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageResponse, CreatePackageErrorBody]:
        """Creates an IoT software package that can be deployed to your fleet. Requires permission to access the
        CreatePackage and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the new software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesRequest | PackagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePackageResponse],
            error_mapper=create_package_error_mapper,
            request_options=request_options,
        )

    def delete_package(
        self, package_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePackageErrorBody]:
        """Deletes a specific version from a software package. Note: All package versions must be deleted before
        deleting the software package. Requires permission to access the DeletePackageVersion action.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_package_error_mapper,
            request_options=request_options,
        )

    def get_package(
        self, package_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPackageResponse, GetPackageErrorBody]:
        """Gets information about the specified software package. Requires permission to access the GetPackage action.

        Args:
            package_name: The name of the target software package.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPackageResponse],
            error_mapper=get_package_error_mapper,
            request_options=request_options,
        )

    def list_packages(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesResponse, ListPackagesErrorBody]:
        """Lists the software packages associated to the account. Requires permission to access the ListPackages action.

        Args:
            max_results: The maximum number of results returned at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackagesResponse],
            error_mapper=list_packages_error_mapper,
            request_options=request_options,
        )

    def update_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequestUpdatePackage | PackagesRequestUpdatePackageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePackageErrorBody]:
        """Updates the supported fields for a specific software package. Requires permission to access the UpdatePackage
        and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesRequestUpdatePackage | PackagesRequestUpdatePackageDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_package_error_mapper,
            request_options=request_options,
        )


class AsyncPackagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequest | PackagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageResponse, CreatePackageErrorBody]:
        """Creates an IoT software package that can be deployed to your fleet. Requires permission to access the
        CreatePackage and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the new software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesRequest | PackagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePackageResponse],
            error_mapper=create_package_error_mapper,
            request_options=request_options,
        )

    async def delete_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePackageErrorBody]:
        """Deletes a specific version from a software package. Note: All package versions must be deleted before
        deleting the software package. Requires permission to access the DeletePackageVersion action.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_package_error_mapper,
            request_options=request_options,
        )

    async def get_package(
        self, package_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPackageResponse, GetPackageErrorBody]:
        """Gets information about the specified software package. Requires permission to access the GetPackage action.

        Args:
            package_name: The name of the target software package.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPackageResponse],
            error_mapper=get_package_error_mapper,
            request_options=request_options,
        )

    async def list_packages(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesResponse, ListPackagesErrorBody]:
        """Lists the software packages associated to the account. Requires permission to access the ListPackages action.

        Args:
            max_results: The maximum number of results returned at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackagesResponse],
            error_mapper=list_packages_error_mapper,
            request_options=request_options,
        )

    async def update_package(
        self,
        package_name: str,
        *,
        client_token: str | None = None,
        body: PackagesRequestUpdatePackage | PackagesRequestUpdatePackageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePackageErrorBody]:
        """Updates the supported fields for a specific software package. Requires permission to access the UpdatePackage
        and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the target software package.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/packages/{packageName}"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesRequestUpdatePackage | PackagesRequestUpdatePackageDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_package_error_mapper,
            request_options=request_options,
        )
