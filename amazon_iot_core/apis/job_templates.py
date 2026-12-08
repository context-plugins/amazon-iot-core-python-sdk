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
from ..errors.create_job_template_error import CreateJobTemplateErrorBody, create_job_template_error_mapper
from ..errors.delete_job_template_error import DeleteJobTemplateErrorBody, delete_job_template_error_mapper
from ..errors.describe_job_template_error import DescribeJobTemplateErrorBody, describe_job_template_error_mapper
from ..errors.list_job_templates_error import ListJobTemplatesErrorBody, list_job_templates_error_mapper
from ..models.create_job_template_response import CreateJobTemplateResponse
from ..models.describe_job_template_response import DescribeJobTemplateResponse
from ..models.job_templates_request import JobTemplatesRequest, JobTemplatesRequestDict
from ..models.list_job_templates_response import ListJobTemplatesResponse
from ..server.server import Server


class JobTemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobTemplatesWithRawResponse(client, server, auth)

    def create_job_template(
        self,
        job_template_id: str,
        *,
        body: JobTemplatesRequest | JobTemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateJobTemplateResponse:
        """Creates a job template. Requires permission to access the CreateJobTemplate action.

        Args:
            job_template_id: A unique identifier for the job template. We recommend using a UUID. Alpha-numeric
                characters, "-", and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalFailureException InvalidRequestException; ThrottlingException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | ConflictException | LimitExceededException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_job_template(job_template_id, body=body, request_options=request_options)
        )

    def delete_job_template(self, job_template_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the specified job template.

        Args:
            job_template_id: The unique identifier of the job template to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_job_template(job_template_id, request_options=request_options))

    def describe_job_template(
        self, job_template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeJobTemplateResponse:
        """Returns information about a job template.

        Args:
            job_template_id: The unique identifier of the job template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_job_template(job_template_id, request_options=request_options))

    def list_job_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobTemplatesResponse:
        """Returns a list of job templates. Requires permission to access the ListJobTemplates action.

        Args:
            max_results: The maximum number of results to return in the list.
            next_token: The token to use to return the next set of results in the list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_job_templates(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> JobTemplatesWithRawResponse:
        return self._with_raw_response


class AsyncJobTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobTemplatesWithRawResponse(client, server, auth)

    async def create_job_template(
        self,
        job_template_id: str,
        *,
        body: JobTemplatesRequest | JobTemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateJobTemplateResponse:
        """Creates a job template. Requires permission to access the CreateJobTemplate action.

        Args:
            job_template_id: A unique identifier for the job template. We recommend using a UUID. Alpha-numeric
                characters, "-", and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalFailureException InvalidRequestException; ThrottlingException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | ConflictException | LimitExceededException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_job_template(
                job_template_id, body=body, request_options=request_options
            ),
        )

    async def delete_job_template(
        self, job_template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the specified job template.

        Args:
            job_template_id: The unique identifier of the job template to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_job_template(job_template_id, request_options=request_options)
        )

    async def describe_job_template(
        self, job_template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeJobTemplateResponse:
        """Returns information about a job template.

        Args:
            job_template_id: The unique identifier of the job template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_job_template(job_template_id, request_options=request_options)
        )

    async def list_job_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobTemplatesResponse:
        """Returns a list of job templates. Requires permission to access the ListJobTemplates action.

        Args:
            max_results: The maximum number of results to return in the list.
            next_token: The token to use to return the next set of results in the list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_templates(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncJobTemplatesWithRawResponse:
        return self._with_raw_response


class JobTemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_job_template(
        self,
        job_template_id: str,
        *,
        body: JobTemplatesRequest | JobTemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]:
        """Creates a job template. Requires permission to access the CreateJobTemplate action.

        Args:
            job_template_id: A unique identifier for the job template. We recommend using a UUID. Alpha-numeric
                characters, "-", and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/job-templates/{jobTemplateId}"),
            path_params=[param[str]("jobTemplateId", job_template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobTemplatesRequest | JobTemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateJobTemplateResponse],
            error_mapper=create_job_template_error_mapper,
            request_options=request_options,
        )

    def delete_job_template(
        self, job_template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteJobTemplateErrorBody]:
        """Deletes the specified job template.

        Args:
            job_template_id: The unique identifier of the job template to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/job-templates/{jobTemplateId}"),
            path_params=[param[str]("jobTemplateId", job_template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_job_template_error_mapper,
            request_options=request_options,
        )

    def describe_job_template(
        self, job_template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]:
        """Returns information about a job template.

        Args:
            job_template_id: The unique identifier of the job template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/job-templates/{jobTemplateId}"),
            path_params=[param[str]("jobTemplateId", job_template_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobTemplateResponse],
            error_mapper=describe_job_template_error_mapper,
            request_options=request_options,
        )

    def list_job_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]:
        """Returns a list of job templates. Requires permission to access the ListJobTemplates action.

        Args:
            max_results: The maximum number of results to return in the list.
            next_token: The token to use to return the next set of results in the list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/job-templates"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobTemplatesResponse],
            error_mapper=list_job_templates_error_mapper,
            request_options=request_options,
        )


class AsyncJobTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_job_template(
        self,
        job_template_id: str,
        *,
        body: JobTemplatesRequest | JobTemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]:
        """Creates a job template. Requires permission to access the CreateJobTemplate action.

        Args:
            job_template_id: A unique identifier for the job template. We recommend using a UUID. Alpha-numeric
                characters, "-", and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/job-templates/{jobTemplateId}"),
            path_params=[param[str]("jobTemplateId", job_template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobTemplatesRequest | JobTemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateJobTemplateResponse],
            error_mapper=create_job_template_error_mapper,
            request_options=request_options,
        )

    async def delete_job_template(
        self, job_template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteJobTemplateErrorBody]:
        """Deletes the specified job template.

        Args:
            job_template_id: The unique identifier of the job template to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/job-templates/{jobTemplateId}"),
            path_params=[param[str]("jobTemplateId", job_template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_job_template_error_mapper,
            request_options=request_options,
        )

    async def describe_job_template(
        self, job_template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]:
        """Returns information about a job template.

        Args:
            job_template_id: The unique identifier of the job template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/job-templates/{jobTemplateId}"),
            path_params=[param[str]("jobTemplateId", job_template_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobTemplateResponse],
            error_mapper=describe_job_template_error_mapper,
            request_options=request_options,
        )

    async def list_job_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]:
        """Returns a list of job templates. Requires permission to access the ListJobTemplates action.

        Args:
            max_results: The maximum number of results to return in the list.
            next_token: The token to use to return the next set of results in the list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/job-templates"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobTemplatesResponse],
            error_mapper=list_job_templates_error_mapper,
            request_options=request_options,
        )
