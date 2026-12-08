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
from ..errors.attach_policy_error import AttachPolicyErrorBody, attach_policy_error_mapper
from ..errors.detach_policy_error import DetachPolicyErrorBody, detach_policy_error_mapper
from ..models.target_policies_request import TargetPoliciesRequest, TargetPoliciesRequestDict
from ..models.target_policies_request_detach_policy import (
    TargetPoliciesRequestDetachPolicy,
    TargetPoliciesRequestDetachPolicyDict,
)
from ..server.server import Server


class TargetPolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TargetPoliciesWithRawResponse(client, server, auth)

    def attach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequest | TargetPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Attaches the specified policy to the specified principal (certificate or other credential). Requires
        permission to access the AttachPolicy action.

        Args:
            policy_name: The name of the policy to attach.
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
        return unwrap(self._with_raw_response.attach_policy(policy_name, body=body, request_options=request_options))

    def detach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Detaches a policy from the specified target. Because of the distributed nature of Amazon Web Services, it can
        take up to five minutes after a policy is detached before it's ready to be deleted. Requires permission to
        access the DetachPolicy action.

        Args:
            policy_name: The policy to detach.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | LimitExceededException | InternalFailureException | ServiceUnavailableException
                | RawError``."""
        return unwrap(self._with_raw_response.detach_policy(policy_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> TargetPoliciesWithRawResponse:
        return self._with_raw_response


class AsyncTargetPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTargetPoliciesWithRawResponse(client, server, auth)

    async def attach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequest | TargetPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Attaches the specified policy to the specified principal (certificate or other credential). Requires
        permission to access the AttachPolicy action.

        Args:
            policy_name: The name of the policy to attach.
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
            await self._with_raw_response.attach_policy(policy_name, body=body, request_options=request_options)
        )

    async def detach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Detaches a policy from the specified target. Because of the distributed nature of Amazon Web Services, it can
        take up to five minutes after a policy is detached before it's ready to be deleted. Requires permission to
        access the DetachPolicy action.

        Args:
            policy_name: The policy to detach.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | LimitExceededException | InternalFailureException | ServiceUnavailableException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.detach_policy(policy_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTargetPoliciesWithRawResponse:
        return self._with_raw_response


class TargetPoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequest | TargetPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AttachPolicyErrorBody]:
        """Attaches the specified policy to the specified principal (certificate or other credential). Requires
        permission to access the AttachPolicy action.

        Args:
            policy_name: The name of the policy to attach.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/target-policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TargetPoliciesRequest | TargetPoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=attach_policy_error_mapper,
            request_options=request_options,
        )

    def detach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DetachPolicyErrorBody]:
        """Detaches a policy from the specified target. Because of the distributed nature of Amazon Web Services, it can
        take up to five minutes after a policy is detached before it's ready to be deleted. Requires permission to
        access the DetachPolicy action.

        Args:
            policy_name: The policy to detach.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/target-policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=detach_policy_error_mapper,
            request_options=request_options,
        )


class AsyncTargetPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequest | TargetPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AttachPolicyErrorBody]:
        """Attaches the specified policy to the specified principal (certificate or other credential). Requires
        permission to access the AttachPolicy action.

        Args:
            policy_name: The name of the policy to attach.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/target-policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TargetPoliciesRequest | TargetPoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=attach_policy_error_mapper,
            request_options=request_options,
        )

    async def detach_policy(
        self,
        policy_name: str,
        *,
        body: TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DetachPolicyErrorBody]:
        """Detaches a policy from the specified target. Because of the distributed nature of Amazon Web Services, it can
        take up to five minutes after a policy is detached before it's ready to be deleted. Requires permission to
        access the DetachPolicy action.

        Args:
            policy_name: The policy to detach.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/target-policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=detach_policy_error_mapper,
            request_options=request_options,
        )
