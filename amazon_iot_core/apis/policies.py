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
from ..errors.create_policy_error import CreatePolicyErrorBody, create_policy_error_mapper
from ..errors.create_policy_version_error import CreatePolicyVersionErrorBody, create_policy_version_error_mapper
from ..errors.delete_policy_error import DeletePolicyErrorBody, delete_policy_error_mapper
from ..errors.delete_policy_version_error import DeletePolicyVersionErrorBody, delete_policy_version_error_mapper
from ..errors.get_policy_error import GetPolicyErrorBody, get_policy_error_mapper
from ..errors.get_policy_version_error import GetPolicyVersionErrorBody, get_policy_version_error_mapper
from ..errors.list_policies_error import ListPoliciesErrorBody, list_policies_error_mapper
from ..errors.list_policy_versions_error import ListPolicyVersionsErrorBody, list_policy_versions_error_mapper
from ..errors.set_default_policy_version_error import (
    SetDefaultPolicyVersionErrorBody,
    set_default_policy_version_error_mapper,
)
from ..models.create_policy_response import CreatePolicyResponse
from ..models.create_policy_version_response import CreatePolicyVersionResponse
from ..models.get_policy_response import GetPolicyResponse
from ..models.get_policy_version_response import GetPolicyVersionResponse
from ..models.list_policies_response import ListPoliciesResponse
from ..models.list_policy_versions_response import ListPolicyVersionsResponse
from ..models.policies_request import PoliciesRequest, PoliciesRequestDict
from ..models.policies_version_request import PoliciesVersionRequest, PoliciesVersionRequestDict
from ..server.server import Server


class Policies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PoliciesWithRawResponse(client, server, auth)

    def create_policy(
        self,
        policy_name: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePolicyResponse:
        """Creates an IoT policy. The created policy is the default version for the policy. This operation creates a
        policy version with a version identifier of 1 and sets 1 as the policy's default version. Requires permission to
        access the CreatePolicy action.

        Args:
            policy_name: The policy name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; MalformedPolicyException; ThrottlingException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_policy(policy_name, body=body, request_options=request_options))

    def create_policy_version(
        self,
        policy_name: str,
        *,
        set_as_default: bool | None = None,
        body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePolicyVersionResponse:
        """Creates a new version of the specified IoT policy. To update a policy, create a new policy version. A managed
        policy can have up to five versions. If the policy has five versions, you must use DeletePolicyVersion to delete
        an existing version before you create a new one. Optionally, you can set the new version as the policy's default
        version. The default version is the operative version (that is, the version that is in effect for the
        certificates to which the policy is attached). Requires permission to access the CreatePolicyVersion action.

        Args:
            policy_name: The policy name.
            set_as_default: Specifies whether the policy version is set as the default. When this parameter is true, the
                new policy version becomes the operative version (that is, the version that is in effect for the
                certificates to which the policy is attached).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; MalformedPolicyException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException
                VersionsLimitExceededException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | VersionsLimitExceededException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_policy_version(
                policy_name, set_as_default=set_as_default, body=body, request_options=request_options
            ),
        )

    def delete_policy(self, policy_name: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the specified policy. A policy cannot be deleted if it has non-default versions or it is attached to
        any certificate. To delete a policy, use the DeletePolicyVersion action to delete all non-default versions of
        the policy; use the DetachPolicy action to detach the policy from any certificate; and then use the DeletePolicy
        action to delete the policy. When a policy is deleted using DeletePolicy, its default version is deleted with
        it. Because of the distributed nature of Amazon Web Services, it can take up to five minutes after a policy is
        detached before it's ready to be deleted. Requires permission to access the DeletePolicy action.

        Args:
            policy_name: The name of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_policy(policy_name, request_options=request_options))

    def delete_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the specified version of the specified policy. You cannot delete the default version of a policy
        using this action. To delete the default version of a policy, use DeletePolicy. To find out which version of a
        policy is marked as the default version, use ListPolicyVersions. Requires permission to access the
        DeletePolicyVersion action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_policy_version(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    def get_policy(self, policy_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPolicyResponse:
        """Gets information about the specified policy with the policy document of the default version. Requires
        permission to access the GetPolicy action.

        Args:
            policy_name: The name of the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_policy(policy_name, request_options=request_options))

    def get_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyVersionResponse:
        """Gets information about the specified policy version. Requires permission to access the GetPolicyVersion
        action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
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
            self._with_raw_response.get_policy_version(policy_name, policy_version_id, request_options=request_options)
        )

    def list_policies(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPoliciesResponse:
        """Lists your policies. Requires permission to access the ListPolicies action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policies(
                marker=marker,
                page_size=page_size,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    def list_policy_versions(
        self, policy_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListPolicyVersionsResponse:
        """Lists the versions of the specified policy and identifies the default version. Requires permission to access
        the ListPolicyVersions action.

        Args:
            policy_name: The policy name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_policy_versions(policy_name, request_options=request_options))

    def set_default_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This action
        affects all certificates to which the policy is attached. To list the principals the policy is attached to, use
        the ListPrincipalPolicies action. Requires permission to access the SetDefaultPolicyVersion action.

        Args:
            policy_name: The policy name.
            policy_version_id: The policy version ID.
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
            self._with_raw_response.set_default_policy_version(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PoliciesWithRawResponse:
        return self._with_raw_response


class AsyncPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPoliciesWithRawResponse(client, server, auth)

    async def create_policy(
        self,
        policy_name: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePolicyResponse:
        """Creates an IoT policy. The created policy is the default version for the policy. This operation creates a
        policy version with a version identifier of 1 and sets 1 as the policy's default version. Requires permission to
        access the CreatePolicy action.

        Args:
            policy_name: The policy name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; MalformedPolicyException; ThrottlingException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_policy(policy_name, body=body, request_options=request_options)
        )

    async def create_policy_version(
        self,
        policy_name: str,
        *,
        set_as_default: bool | None = None,
        body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePolicyVersionResponse:
        """Creates a new version of the specified IoT policy. To update a policy, create a new policy version. A managed
        policy can have up to five versions. If the policy has five versions, you must use DeletePolicyVersion to delete
        an existing version before you create a new one. Optionally, you can set the new version as the policy's default
        version. The default version is the operative version (that is, the version that is in effect for the
        certificates to which the policy is attached). Requires permission to access the CreatePolicyVersion action.

        Args:
            policy_name: The policy name.
            set_as_default: Specifies whether the policy version is set as the default. When this parameter is true, the
                new policy version becomes the operative version (that is, the version that is in effect for the
                certificates to which the policy is attached).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; MalformedPolicyException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException
                VersionsLimitExceededException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | VersionsLimitExceededException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_policy_version(
                policy_name, set_as_default=set_as_default, body=body, request_options=request_options
            ),
        )

    async def delete_policy(self, policy_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes the specified policy. A policy cannot be deleted if it has non-default versions or it is attached to
        any certificate. To delete a policy, use the DeletePolicyVersion action to delete all non-default versions of
        the policy; use the DetachPolicy action to detach the policy from any certificate; and then use the DeletePolicy
        action to delete the policy. When a policy is deleted using DeletePolicy, its default version is deleted with
        it. Because of the distributed nature of Amazon Web Services, it can take up to five minutes after a policy is
        detached before it's ready to be deleted. Requires permission to access the DeletePolicy action.

        Args:
            policy_name: The name of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_policy(policy_name, request_options=request_options))

    async def delete_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the specified version of the specified policy. You cannot delete the default version of a policy
        using this action. To delete the default version of a policy, use DeletePolicy. To find out which version of a
        policy is marked as the default version, use ListPolicyVersions. Requires permission to access the
        DeletePolicyVersion action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_policy_version(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    async def get_policy(
        self, policy_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyResponse:
        """Gets information about the specified policy with the policy document of the default version. Requires
        permission to access the GetPolicy action.

        Args:
            policy_name: The name of the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_policy(policy_name, request_options=request_options))

    async def get_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyVersionResponse:
        """Gets information about the specified policy version. Requires permission to access the GetPolicyVersion
        action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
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
            await self._with_raw_response.get_policy_version(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    async def list_policies(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPoliciesResponse:
        """Lists your policies. Requires permission to access the ListPolicies action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policies(
                marker=marker,
                page_size=page_size,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    async def list_policy_versions(
        self, policy_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListPolicyVersionsResponse:
        """Lists the versions of the specified policy and identifies the default version. Requires permission to access
        the ListPolicyVersions action.

        Args:
            policy_name: The policy name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.list_policy_versions(policy_name, request_options=request_options))

    async def set_default_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This action
        affects all certificates to which the policy is attached. To list the principals the policy is attached to, use
        the ListPrincipalPolicies action. Requires permission to access the SetDefaultPolicyVersion action.

        Args:
            policy_name: The policy name.
            policy_version_id: The policy version ID.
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
            await self._with_raw_response.set_default_policy_version(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPoliciesWithRawResponse:
        return self._with_raw_response


class PoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_policy(
        self,
        policy_name: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]:
        """Creates an IoT policy. The created policy is the default version for the policy. This operation creates a
        policy version with a version identifier of 1 and sets 1 as the policy's default version. Requires permission to
        access the CreatePolicy action.

        Args:
            policy_name: The policy name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequest | PoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePolicyResponse],
            error_mapper=create_policy_error_mapper,
            request_options=request_options,
        )

    def create_policy_version(
        self,
        policy_name: str,
        *,
        set_as_default: bool | None = None,
        body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyVersionResponse, CreatePolicyVersionErrorBody]:
        """Creates a new version of the specified IoT policy. To update a policy, create a new policy version. A managed
        policy can have up to five versions. If the policy has five versions, you must use DeletePolicyVersion to delete
        an existing version before you create a new one. Optionally, you can set the new version as the policy's default
        version. The default version is the operative version (that is, the version that is in effect for the
        certificates to which the policy is attached). Requires permission to access the CreatePolicyVersion action.

        Args:
            policy_name: The policy name.
            set_as_default: Specifies whether the policy version is set as the default. When this parameter is true, the
                new policy version becomes the operative version (that is, the version that is in effect for the
                certificates to which the policy is attached).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies/{policyName}/version"),
            path_params=[param[str]("policyName", policy_name)],
            query_params=[param[bool | None]("setAsDefault", set_as_default)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesVersionRequest | PoliciesVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePolicyVersionResponse],
            error_mapper=create_policy_version_error_mapper,
            request_options=request_options,
        )

    def delete_policy(
        self, policy_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePolicyErrorBody]:
        """Deletes the specified policy. A policy cannot be deleted if it has non-default versions or it is attached to
        any certificate. To delete a policy, use the DeletePolicyVersion action to delete all non-default versions of
        the policy; use the DetachPolicy action to detach the policy from any certificate; and then use the DeletePolicy
        action to delete the policy. When a policy is deleted using DeletePolicy, its default version is deleted with
        it. Because of the distributed nature of Amazon Web Services, it can take up to five minutes after a policy is
        detached before it's ready to be deleted. Requires permission to access the DeletePolicy action.

        Args:
            policy_name: The name of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    def delete_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePolicyVersionErrorBody]:
        """Deletes the specified version of the specified policy. You cannot delete the default version of a policy
        using this action. To delete the default version of a policy, use DeletePolicy. To find out which version of a
        policy is marked as the default version, use ListPolicyVersions. Requires permission to access the
        DeletePolicyVersion action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{policyName}/version/{policyVersionId}"),
            path_params=[param[str]("policyName", policy_name), param[str]("policyVersionId", policy_version_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_policy_version_error_mapper,
            request_options=request_options,
        )

    def get_policy(
        self, policy_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]:
        """Gets information about the specified policy with the policy document of the default version. Requires
        permission to access the GetPolicy action.

        Args:
            policy_name: The name of the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyResponse],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    def get_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyVersionResponse, GetPolicyVersionErrorBody]:
        """Gets information about the specified policy version. Requires permission to access the GetPolicyVersion
        action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{policyName}/version/{policyVersionId}"),
            path_params=[param[str]("policyName", policy_name), param[str]("policyVersionId", policy_version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyVersionResponse],
            error_mapper=get_policy_version_error_mapper,
            request_options=request_options,
        )

    def list_policies(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]:
        """Lists your policies. Requires permission to access the ListPolicies action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPoliciesResponse],
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    def list_policy_versions(
        self, policy_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListPolicyVersionsResponse, ListPolicyVersionsErrorBody]:
        """Lists the versions of the specified policy and identifies the default version. Requires permission to access
        the ListPolicyVersions action.

        Args:
            policy_name: The policy name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{policyName}/version"),
            path_params=[param[str]("policyName", policy_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyVersionsResponse],
            error_mapper=list_policy_versions_error_mapper,
            request_options=request_options,
        )

    def set_default_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, SetDefaultPolicyVersionErrorBody]:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This action
        affects all certificates to which the policy is attached. To list the principals the policy is attached to, use
        the ListPrincipalPolicies action. Requires permission to access the SetDefaultPolicyVersion action.

        Args:
            policy_name: The policy name.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/policies/{policyName}/version/{policyVersionId}"),
            path_params=[param[str]("policyName", policy_name), param[str]("policyVersionId", policy_version_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=set_default_policy_version_error_mapper,
            request_options=request_options,
        )


class AsyncPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_policy(
        self,
        policy_name: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]:
        """Creates an IoT policy. The created policy is the default version for the policy. This operation creates a
        policy version with a version identifier of 1 and sets 1 as the policy's default version. Requires permission to
        access the CreatePolicy action.

        Args:
            policy_name: The policy name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequest | PoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePolicyResponse],
            error_mapper=create_policy_error_mapper,
            request_options=request_options,
        )

    async def create_policy_version(
        self,
        policy_name: str,
        *,
        set_as_default: bool | None = None,
        body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyVersionResponse, CreatePolicyVersionErrorBody]:
        """Creates a new version of the specified IoT policy. To update a policy, create a new policy version. A managed
        policy can have up to five versions. If the policy has five versions, you must use DeletePolicyVersion to delete
        an existing version before you create a new one. Optionally, you can set the new version as the policy's default
        version. The default version is the operative version (that is, the version that is in effect for the
        certificates to which the policy is attached). Requires permission to access the CreatePolicyVersion action.

        Args:
            policy_name: The policy name.
            set_as_default: Specifies whether the policy version is set as the default. When this parameter is true, the
                new policy version becomes the operative version (that is, the version that is in effect for the
                certificates to which the policy is attached).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies/{policyName}/version"),
            path_params=[param[str]("policyName", policy_name)],
            query_params=[param[bool | None]("setAsDefault", set_as_default)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesVersionRequest | PoliciesVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePolicyVersionResponse],
            error_mapper=create_policy_version_error_mapper,
            request_options=request_options,
        )

    async def delete_policy(
        self, policy_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePolicyErrorBody]:
        """Deletes the specified policy. A policy cannot be deleted if it has non-default versions or it is attached to
        any certificate. To delete a policy, use the DeletePolicyVersion action to delete all non-default versions of
        the policy; use the DetachPolicy action to detach the policy from any certificate; and then use the DeletePolicy
        action to delete the policy. When a policy is deleted using DeletePolicy, its default version is deleted with
        it. Because of the distributed nature of Amazon Web Services, it can take up to five minutes after a policy is
        detached before it's ready to be deleted. Requires permission to access the DeletePolicy action.

        Args:
            policy_name: The name of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePolicyVersionErrorBody]:
        """Deletes the specified version of the specified policy. You cannot delete the default version of a policy
        using this action. To delete the default version of a policy, use DeletePolicy. To find out which version of a
        policy is marked as the default version, use ListPolicyVersions. Requires permission to access the
        DeletePolicyVersion action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{policyName}/version/{policyVersionId}"),
            path_params=[param[str]("policyName", policy_name), param[str]("policyVersionId", policy_version_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_policy_version_error_mapper,
            request_options=request_options,
        )

    async def get_policy(
        self, policy_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]:
        """Gets information about the specified policy with the policy document of the default version. Requires
        permission to access the GetPolicy action.

        Args:
            policy_name: The name of the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{policyName}"),
            path_params=[param[str]("policyName", policy_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyResponse],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    async def get_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyVersionResponse, GetPolicyVersionErrorBody]:
        """Gets information about the specified policy version. Requires permission to access the GetPolicyVersion
        action.

        Args:
            policy_name: The name of the policy.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{policyName}/version/{policyVersionId}"),
            path_params=[param[str]("policyName", policy_name), param[str]("policyVersionId", policy_version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyVersionResponse],
            error_mapper=get_policy_version_error_mapper,
            request_options=request_options,
        )

    async def list_policies(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]:
        """Lists your policies. Requires permission to access the ListPolicies action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPoliciesResponse],
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    async def list_policy_versions(
        self, policy_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListPolicyVersionsResponse, ListPolicyVersionsErrorBody]:
        """Lists the versions of the specified policy and identifies the default version. Requires permission to access
        the ListPolicyVersions action.

        Args:
            policy_name: The policy name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{policyName}/version"),
            path_params=[param[str]("policyName", policy_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyVersionsResponse],
            error_mapper=list_policy_versions_error_mapper,
            request_options=request_options,
        )

    async def set_default_policy_version(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, SetDefaultPolicyVersionErrorBody]:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This action
        affects all certificates to which the policy is attached. To list the principals the policy is attached to, use
        the ListPrincipalPolicies action. Requires permission to access the SetDefaultPolicyVersion action.

        Args:
            policy_name: The policy name.
            policy_version_id: The policy version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/policies/{policyName}/version/{policyVersionId}"),
            path_params=[param[str]("policyName", policy_name), param[str]("policyVersionId", policy_version_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=set_default_policy_version_error_mapper,
            request_options=request_options,
        )
