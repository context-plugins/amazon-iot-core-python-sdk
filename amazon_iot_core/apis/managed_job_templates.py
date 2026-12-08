from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.describe_managed_job_template_error import (
    DescribeManagedJobTemplateErrorBody,
    describe_managed_job_template_error_mapper,
)
from ..errors.list_managed_job_templates_error import (
    ListManagedJobTemplatesErrorBody,
    list_managed_job_templates_error_mapper,
)
from ..models.describe_managed_job_template_response import DescribeManagedJobTemplateResponse
from ..models.list_managed_job_templates_response import ListManagedJobTemplatesResponse
from ..server.server import Server


class ManagedJobTemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ManagedJobTemplatesWithRawResponse(client, server, auth)

    def describe_managed_job_template(
        self,
        template_name: str,
        *,
        template_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeManagedJobTemplateResponse:
        """View details of a managed job template.

        Args:
            template_name: The unique name of a managed job template, which is required.
            template_version: An optional parameter to specify version of a managed template. If not specified, the
                pre-defined default version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_managed_job_template(
                template_name, template_version=template_version, request_options=request_options
            ),
        )

    def list_managed_job_templates(
        self,
        *,
        template_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListManagedJobTemplatesResponse:
        """Returns a list of managed job templates.

        Args:
            template_name: An optional parameter for template name. If specified, only the versions of the managed job
                templates that have the specified template name will be returned.
            max_results: Maximum number of entries that can be returned.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_managed_job_templates(
                template_name=template_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ManagedJobTemplatesWithRawResponse:
        return self._with_raw_response


class AsyncManagedJobTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncManagedJobTemplatesWithRawResponse(client, server, auth)

    async def describe_managed_job_template(
        self,
        template_name: str,
        *,
        template_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeManagedJobTemplateResponse:
        """View details of a managed job template.

        Args:
            template_name: The unique name of a managed job template, which is required.
            template_version: An optional parameter to specify version of a managed template. If not specified, the
                pre-defined default version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_managed_job_template(
                template_name, template_version=template_version, request_options=request_options
            ),
        )

    async def list_managed_job_templates(
        self,
        *,
        template_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListManagedJobTemplatesResponse:
        """Returns a list of managed job templates.

        Args:
            template_name: An optional parameter for template name. If specified, only the versions of the managed job
                templates that have the specified template name will be returned.
            max_results: Maximum number of entries that can be returned.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_managed_job_templates(
                template_name=template_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncManagedJobTemplatesWithRawResponse:
        return self._with_raw_response


class ManagedJobTemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_managed_job_template(
        self,
        template_name: str,
        *,
        template_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeManagedJobTemplateResponse, DescribeManagedJobTemplateErrorBody]:
        """View details of a managed job template.

        Args:
            template_name: The unique name of a managed job template, which is required.
            template_version: An optional parameter to specify version of a managed template. If not specified, the
                pre-defined default version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/managed-job-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[str | None]("templateVersion", template_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeManagedJobTemplateResponse],
            error_mapper=describe_managed_job_template_error_mapper,
            request_options=request_options,
        )

    def list_managed_job_templates(
        self,
        *,
        template_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedJobTemplatesResponse, ListManagedJobTemplatesErrorBody]:
        """Returns a list of managed job templates.

        Args:
            template_name: An optional parameter for template name. If specified, only the versions of the managed job
                templates that have the specified template name will be returned.
            max_results: Maximum number of entries that can be returned.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/managed-job-templates"),
            query_params=[
                param[str | None]("templateName", template_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListManagedJobTemplatesResponse],
            error_mapper=list_managed_job_templates_error_mapper,
            request_options=request_options,
        )


class AsyncManagedJobTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_managed_job_template(
        self,
        template_name: str,
        *,
        template_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeManagedJobTemplateResponse, DescribeManagedJobTemplateErrorBody]:
        """View details of a managed job template.

        Args:
            template_name: The unique name of a managed job template, which is required.
            template_version: An optional parameter to specify version of a managed template. If not specified, the
                pre-defined default version is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/managed-job-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[str | None]("templateVersion", template_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeManagedJobTemplateResponse],
            error_mapper=describe_managed_job_template_error_mapper,
            request_options=request_options,
        )

    async def list_managed_job_templates(
        self,
        *,
        template_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedJobTemplatesResponse, ListManagedJobTemplatesErrorBody]:
        """Returns a list of managed job templates.

        Args:
            template_name: An optional parameter for template name. If specified, only the versions of the managed job
                templates that have the specified template name will be returned.
            max_results: Maximum number of entries that can be returned.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/managed-job-templates"),
            query_params=[
                param[str | None]("templateName", template_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListManagedJobTemplatesResponse],
            error_mapper=list_managed_job_templates_error_mapper,
            request_options=request_options,
        )
