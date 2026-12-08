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
from ..errors.create_package_version_error import CreatePackageVersionErrorBody, create_package_version_error_mapper
from ..errors.create_policy_version2_error import CreatePolicyVersion2ErrorBody, create_policy_version2_error_mapper
from ..errors.create_provisioning_template_version2_error import (
    CreateProvisioningTemplateVersion2ErrorBody,
    create_provisioning_template_version2_error_mapper,
)
from ..errors.delete_package_version_error import DeletePackageVersionErrorBody, delete_package_version_error_mapper
from ..errors.delete_policy_version2_error import DeletePolicyVersion2ErrorBody, delete_policy_version2_error_mapper
from ..errors.delete_provisioning_template_version2_error import (
    DeleteProvisioningTemplateVersion2ErrorBody,
    delete_provisioning_template_version2_error_mapper,
)
from ..errors.describe_provisioning_template_version2_error import (
    DescribeProvisioningTemplateVersion2ErrorBody,
    describe_provisioning_template_version2_error_mapper,
)
from ..errors.get_package_version_error import GetPackageVersionErrorBody, get_package_version_error_mapper
from ..errors.get_policy_version2_error import GetPolicyVersion2ErrorBody, get_policy_version2_error_mapper
from ..errors.list_package_versions_error import ListPackageVersionsErrorBody, list_package_versions_error_mapper
from ..errors.list_policy_versions2_error import ListPolicyVersions2ErrorBody, list_policy_versions2_error_mapper
from ..errors.list_provisioning_template_versions2_error import (
    ListProvisioningTemplateVersions2ErrorBody,
    list_provisioning_template_versions2_error_mapper,
)
from ..errors.set_default_policy_version2_error import (
    SetDefaultPolicyVersion2ErrorBody,
    set_default_policy_version2_error_mapper,
)
from ..errors.update_package_version_error import UpdatePackageVersionErrorBody, update_package_version_error_mapper
from ..models.create_package_version_response import CreatePackageVersionResponse
from ..models.create_policy_version_response import CreatePolicyVersionResponse
from ..models.create_provisioning_template_version_response import CreateProvisioningTemplateVersionResponse
from ..models.describe_provisioning_template_version_response import DescribeProvisioningTemplateVersionResponse
from ..models.enums.status_list_package_versions import StatusListPackageVersionsOrStr
from ..models.get_package_version_response import GetPackageVersionResponse
from ..models.get_policy_version_response import GetPolicyVersionResponse
from ..models.list_package_versions_response import ListPackageVersionsResponse
from ..models.list_policy_versions_response import ListPolicyVersionsResponse
from ..models.list_provisioning_template_versions_response import ListProvisioningTemplateVersionsResponse
from ..models.packages_versions_request import PackagesVersionsRequest, PackagesVersionsRequestDict
from ..models.packages_versions_request_update_package_version import (
    PackagesVersionsRequestUpdatePackageVersion,
    PackagesVersionsRequestUpdatePackageVersionDict,
)
from ..models.policies_version_request import PoliciesVersionRequest, PoliciesVersionRequestDict
from ..models.provisioning_templates_versions_request import (
    ProvisioningTemplatesVersionsRequest,
    ProvisioningTemplatesVersionsRequestDict,
)
from ..server.server import Server


class Versions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VersionsWithRawResponse(client, server, auth)

    def create_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsRequest | PackagesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePackageVersionResponse:
        """Creates a new version for an existing IoT software package. Requires permission to access the
        CreatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the new package version.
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
            self._with_raw_response.create_package_version(
                package_name, version_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    def create_policy_version2(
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
            self._with_raw_response.create_policy_version2(
                policy_name, set_as_default=set_as_default, body=body, request_options=request_options
            ),
        )

    def create_provisioning_template_version2(
        self,
        template_name: str,
        *,
        set_as_default: bool | None = None,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProvisioningTemplateVersionResponse:
        """Creates a new version of a provisioning template. Requires permission to access the
        CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            set_as_default: Sets a fleet provision template version as the default version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; VersionsLimitExceededException InternalFailureException
                InvalidRequestException; ThrottlingException ResourceNotFoundException UnauthorizedException ``error``
                is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                ConflictingResourceUpdateException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.create_provisioning_template_version2(
                template_name, set_as_default=set_as_default, body=body, request_options=request_options
            ),
        )

    def delete_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specific version from a software package. Note: If a package version is designated as default, you
        must remove the designation from the software package using the UpdatePackage action.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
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
            self._with_raw_response.delete_package_version(
                package_name, version_name, client_token=client_token, request_options=request_options
            ),
        )

    def delete_policy_version2(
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
            self._with_raw_response.delete_policy_version2(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    def delete_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a provisioning template version. Requires permission to access the DeleteProvisioningTemplateVersion
        action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; DeleteConflictException InternalFailureException
                InvalidRequestException; ThrottlingException ResourceNotFoundException UnauthorizedException ``error``
                is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                ConflictingResourceUpdateException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_provisioning_template_version2(
                template_name, version_id, request_options=request_options
            ),
        )

    def describe_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeProvisioningTemplateVersionResponse:
        """Returns information about a provisioning template version. Requires permission to access the
        DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_provisioning_template_version2(
                template_name, version_id, request_options=request_options
            ),
        )

    def get_package_version(
        self, package_name: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPackageVersionResponse:
        """Gets information about the specified package version. Requires permission to access the GetPackageVersion
        action.

        Args:
            package_name: The name of the associated package.
            version_name: The name of the target package version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_package_version(package_name, version_name, request_options=request_options)
        )

    def get_policy_version2(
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
            self._with_raw_response.get_policy_version2(policy_name, policy_version_id, request_options=request_options)
        )

    def list_package_versions(
        self,
        package_name: str,
        *,
        status: StatusListPackageVersionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackageVersionsResponse:
        """Lists the software package versions associated to the account. Requires permission to access the
        ListPackageVersions action.

        Args:
            package_name: The name of the target software package.
            status: The status of the package version. For more information, see Package version lifecycle.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_package_versions(
                package_name,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_policy_versions2(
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
        return unwrap(self._with_raw_response.list_policy_versions2(policy_name, request_options=request_options))

    def list_provisioning_template_versions2(
        self,
        template_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProvisioningTemplateVersionsResponse:
        """A list of provisioning template versions. Requires permission to access the ListProvisioningTemplateVersions
        action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_provisioning_template_versions2(
                template_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def set_default_policy_version2(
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
            self._with_raw_response.set_default_policy_version2(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    def update_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: (
            PackagesVersionsRequestUpdatePackageVersion | PackagesVersionsRequestUpdatePackageVersionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the supported fields for a specific package version. Requires permission to access the
        UpdatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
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
            self._with_raw_response.update_package_version(
                package_name, version_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> VersionsWithRawResponse:
        return self._with_raw_response


class AsyncVersions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVersionsWithRawResponse(client, server, auth)

    async def create_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsRequest | PackagesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePackageVersionResponse:
        """Creates a new version for an existing IoT software package. Requires permission to access the
        CreatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the new package version.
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
            await self._with_raw_response.create_package_version(
                package_name, version_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    async def create_policy_version2(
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
            await self._with_raw_response.create_policy_version2(
                policy_name, set_as_default=set_as_default, body=body, request_options=request_options
            ),
        )

    async def create_provisioning_template_version2(
        self,
        template_name: str,
        *,
        set_as_default: bool | None = None,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProvisioningTemplateVersionResponse:
        """Creates a new version of a provisioning template. Requires permission to access the
        CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            set_as_default: Sets a fleet provision template version as the default version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; VersionsLimitExceededException InternalFailureException
                InvalidRequestException; ThrottlingException ResourceNotFoundException UnauthorizedException ``error``
                is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                ConflictingResourceUpdateException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_provisioning_template_version2(
                template_name, set_as_default=set_as_default, body=body, request_options=request_options
            ),
        )

    async def delete_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specific version from a software package. Note: If a package version is designated as default, you
        must remove the designation from the software package using the UpdatePackage action.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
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
            await self._with_raw_response.delete_package_version(
                package_name, version_name, client_token=client_token, request_options=request_options
            ),
        )

    async def delete_policy_version2(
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
            await self._with_raw_response.delete_policy_version2(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    async def delete_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a provisioning template version. Requires permission to access the DeleteProvisioningTemplateVersion
        action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; DeleteConflictException InternalFailureException
                InvalidRequestException; ThrottlingException ResourceNotFoundException UnauthorizedException ``error``
                is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                ConflictingResourceUpdateException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_provisioning_template_version2(
                template_name, version_id, request_options=request_options
            ),
        )

    async def describe_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeProvisioningTemplateVersionResponse:
        """Returns information about a provisioning template version. Requires permission to access the
        DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_provisioning_template_version2(
                template_name, version_id, request_options=request_options
            ),
        )

    async def get_package_version(
        self, package_name: str, version_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPackageVersionResponse:
        """Gets information about the specified package version. Requires permission to access the GetPackageVersion
        action.

        Args:
            package_name: The name of the associated package.
            version_name: The name of the target package version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_package_version(
                package_name, version_name, request_options=request_options
            ),
        )

    async def get_policy_version2(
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
            await self._with_raw_response.get_policy_version2(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    async def list_package_versions(
        self,
        package_name: str,
        *,
        status: StatusListPackageVersionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackageVersionsResponse:
        """Lists the software package versions associated to the account. Requires permission to access the
        ListPackageVersions action.

        Args:
            package_name: The name of the target software package.
            status: The status of the package version. For more information, see Package version lifecycle.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_package_versions(
                package_name,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_policy_versions2(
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
        return unwrap(await self._with_raw_response.list_policy_versions2(policy_name, request_options=request_options))

    async def list_provisioning_template_versions2(
        self,
        template_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProvisioningTemplateVersionsResponse:
        """A list of provisioning template versions. Requires permission to access the ListProvisioningTemplateVersions
        action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_provisioning_template_versions2(
                template_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def set_default_policy_version2(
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
            await self._with_raw_response.set_default_policy_version2(
                policy_name, policy_version_id, request_options=request_options
            ),
        )

    async def update_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: (
            PackagesVersionsRequestUpdatePackageVersion | PackagesVersionsRequestUpdatePackageVersionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the supported fields for a specific package version. Requires permission to access the
        UpdatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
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
            await self._with_raw_response.update_package_version(
                package_name, version_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVersionsWithRawResponse:
        return self._with_raw_response


class VersionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsRequest | PackagesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageVersionResponse, CreatePackageVersionErrorBody]:
        """Creates a new version for an existing IoT software package. Requires permission to access the
        CreatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesVersionsRequest | PackagesVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePackageVersionResponse],
            error_mapper=create_package_version_error_mapper,
            request_options=request_options,
        )

    def create_policy_version2(
        self,
        policy_name: str,
        *,
        set_as_default: bool | None = None,
        body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyVersionResponse, CreatePolicyVersion2ErrorBody]:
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
            error_mapper=create_policy_version2_error_mapper,
            request_options=request_options,
        )

    def create_provisioning_template_version2(
        self,
        template_name: str,
        *,
        set_as_default: bool | None = None,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersion2ErrorBody]:
        """Creates a new version of a provisioning template. Requires permission to access the
        CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            set_as_default: Sets a fleet provision template version as the default version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[bool | None]("setAsDefault", set_as_default)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProvisioningTemplateVersionResponse],
            error_mapper=create_provisioning_template_version2_error_mapper,
            request_options=request_options,
        )

    def delete_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePackageVersionErrorBody]:
        """Deletes a specific version from a software package. Note: If a package version is designated as default, you
        must remove the designation from the software package using the UpdatePackage action.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_package_version_error_mapper,
            request_options=request_options,
        )

    def delete_policy_version2(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePolicyVersion2ErrorBody]:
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
            error_mapper=delete_policy_version2_error_mapper,
            request_options=request_options,
        )

    def delete_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateVersion2ErrorBody]:
        """Deletes a provisioning template version. Requires permission to access the DeleteProvisioningTemplateVersion
        action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_provisioning_template_version2_error_mapper,
            request_options=request_options,
        )

    def describe_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersion2ErrorBody]:
        """Returns information about a provisioning template version. Requires permission to access the
        DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeProvisioningTemplateVersionResponse],
            error_mapper=describe_provisioning_template_version2_error_mapper,
            request_options=request_options,
        )

    def get_package_version(
        self, package_name: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPackageVersionResponse, GetPackageVersionErrorBody]:
        """Gets information about the specified package version. Requires permission to access the GetPackageVersion
        action.

        Args:
            package_name: The name of the associated package.
            version_name: The name of the target package version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPackageVersionResponse],
            error_mapper=get_package_version_error_mapper,
            request_options=request_options,
        )

    def get_policy_version2(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyVersionResponse, GetPolicyVersion2ErrorBody]:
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
            error_mapper=get_policy_version2_error_mapper,
            request_options=request_options,
        )

    def list_package_versions(
        self,
        package_name: str,
        *,
        status: StatusListPackageVersionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionsResponse, ListPackageVersionsErrorBody]:
        """Lists the software package versions associated to the account. Requires permission to access the
        ListPackageVersions action.

        Args:
            package_name: The name of the target software package.
            status: The status of the package version. For more information, see Package version lifecycle.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}/versions"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[
                param[StatusListPackageVersionsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackageVersionsResponse],
            error_mapper=list_package_versions_error_mapper,
            request_options=request_options,
        )

    def list_policy_versions2(
        self, policy_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListPolicyVersionsResponse, ListPolicyVersions2ErrorBody]:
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
            error_mapper=list_policy_versions2_error_mapper,
            request_options=request_options,
        )

    def list_provisioning_template_versions2(
        self,
        template_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersions2ErrorBody]:
        """A list of provisioning template versions. Requires permission to access the ListProvisioningTemplateVersions
        action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProvisioningTemplateVersionsResponse],
            error_mapper=list_provisioning_template_versions2_error_mapper,
            request_options=request_options,
        )

    def set_default_policy_version2(
        self, policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, SetDefaultPolicyVersion2ErrorBody]:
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
            error_mapper=set_default_policy_version2_error_mapper,
            request_options=request_options,
        )

    def update_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: (
            PackagesVersionsRequestUpdatePackageVersion | PackagesVersionsRequestUpdatePackageVersionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePackageVersionErrorBody]:
        """Updates the supported fields for a specific package version. Requires permission to access the
        UpdatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PackagesVersionsRequestUpdatePackageVersion | PackagesVersionsRequestUpdatePackageVersionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_package_version_error_mapper,
            request_options=request_options,
        )


class AsyncVersionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsRequest | PackagesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageVersionResponse, CreatePackageVersionErrorBody]:
        """Creates a new version for an existing IoT software package. Requires permission to access the
        CreatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesVersionsRequest | PackagesVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePackageVersionResponse],
            error_mapper=create_package_version_error_mapper,
            request_options=request_options,
        )

    async def create_policy_version2(
        self,
        policy_name: str,
        *,
        set_as_default: bool | None = None,
        body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyVersionResponse, CreatePolicyVersion2ErrorBody]:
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
            error_mapper=create_policy_version2_error_mapper,
            request_options=request_options,
        )

    async def create_provisioning_template_version2(
        self,
        template_name: str,
        *,
        set_as_default: bool | None = None,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersion2ErrorBody]:
        """Creates a new version of a provisioning template. Requires permission to access the
        CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            set_as_default: Sets a fleet provision template version as the default version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[bool | None]("setAsDefault", set_as_default)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProvisioningTemplateVersionResponse],
            error_mapper=create_provisioning_template_version2_error_mapper,
            request_options=request_options,
        )

    async def delete_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePackageVersionErrorBody]:
        """Deletes a specific version from a software package. Note: If a package version is designated as default, you
        must remove the designation from the software package using the UpdatePackage action.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_package_version_error_mapper,
            request_options=request_options,
        )

    async def delete_policy_version2(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePolicyVersion2ErrorBody]:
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
            error_mapper=delete_policy_version2_error_mapper,
            request_options=request_options,
        )

    async def delete_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateVersion2ErrorBody]:
        """Deletes a provisioning template version. Requires permission to access the DeleteProvisioningTemplateVersion
        action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_provisioning_template_version2_error_mapper,
            request_options=request_options,
        )

    async def describe_provisioning_template_version2(
        self, template_name: str, version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersion2ErrorBody]:
        """Returns information about a provisioning template version. Requires permission to access the
        DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeProvisioningTemplateVersionResponse],
            error_mapper=describe_provisioning_template_version2_error_mapper,
            request_options=request_options,
        )

    async def get_package_version(
        self, package_name: str, version_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPackageVersionResponse, GetPackageVersionErrorBody]:
        """Gets information about the specified package version. Requires permission to access the GetPackageVersion
        action.

        Args:
            package_name: The name of the associated package.
            version_name: The name of the target package version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPackageVersionResponse],
            error_mapper=get_package_version_error_mapper,
            request_options=request_options,
        )

    async def get_policy_version2(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyVersionResponse, GetPolicyVersion2ErrorBody]:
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
            error_mapper=get_policy_version2_error_mapper,
            request_options=request_options,
        )

    async def list_package_versions(
        self,
        package_name: str,
        *,
        status: StatusListPackageVersionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackageVersionsResponse, ListPackageVersionsErrorBody]:
        """Lists the software package versions associated to the account. Requires permission to access the
        ListPackageVersions action.

        Args:
            package_name: The name of the target software package.
            status: The status of the package version. For more information, see Package version lifecycle.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}/versions"),
            path_params=[param[str]("packageName", package_name)],
            query_params=[
                param[StatusListPackageVersionsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackageVersionsResponse],
            error_mapper=list_package_versions_error_mapper,
            request_options=request_options,
        )

    async def list_policy_versions2(
        self, policy_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListPolicyVersionsResponse, ListPolicyVersions2ErrorBody]:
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
            error_mapper=list_policy_versions2_error_mapper,
            request_options=request_options,
        )

    async def list_provisioning_template_versions2(
        self,
        template_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersions2ErrorBody]:
        """A list of provisioning template versions. Requires permission to access the ListProvisioningTemplateVersions
        action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProvisioningTemplateVersionsResponse],
            error_mapper=list_provisioning_template_versions2_error_mapper,
            request_options=request_options,
        )

    async def set_default_policy_version2(
        self, policy_name: str, policy_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, SetDefaultPolicyVersion2ErrorBody]:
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
            error_mapper=set_default_policy_version2_error_mapper,
            request_options=request_options,
        )

    async def update_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: (
            PackagesVersionsRequestUpdatePackageVersion | PackagesVersionsRequestUpdatePackageVersionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePackageVersionErrorBody]:
        """Updates the supported fields for a specific package version. Requires permission to access the
        UpdatePackageVersion and GetIndexingConfiguration actions.

        Args:
            package_name: The name of the associated software package.
            version_name: The name of the target package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PackagesVersionsRequestUpdatePackageVersion | PackagesVersionsRequestUpdatePackageVersionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_package_version_error_mapper,
            request_options=request_options,
        )
