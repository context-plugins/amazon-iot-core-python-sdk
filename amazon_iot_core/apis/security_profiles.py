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
from ..errors.attach_security_profile_error import AttachSecurityProfileErrorBody, attach_security_profile_error_mapper
from ..errors.create_security_profile_error import CreateSecurityProfileErrorBody, create_security_profile_error_mapper
from ..errors.delete_security_profile_error import DeleteSecurityProfileErrorBody, delete_security_profile_error_mapper
from ..errors.describe_security_profile_error import (
    DescribeSecurityProfileErrorBody,
    describe_security_profile_error_mapper,
)
from ..errors.detach_security_profile_error import DetachSecurityProfileErrorBody, detach_security_profile_error_mapper
from ..errors.list_security_profiles_error import ListSecurityProfilesErrorBody, list_security_profiles_error_mapper
from ..errors.list_targets_for_security_profile_error import (
    ListTargetsForSecurityProfileErrorBody,
    list_targets_for_security_profile_error_mapper,
)
from ..errors.update_security_profile_error import UpdateSecurityProfileErrorBody, update_security_profile_error_mapper
from ..models.create_security_profile_response import CreateSecurityProfileResponse
from ..models.describe_security_profile_response import DescribeSecurityProfileResponse
from ..models.list_security_profiles_response import ListSecurityProfilesResponse
from ..models.list_targets_for_security_profile_response import ListTargetsForSecurityProfileResponse
from ..models.security_profiles_request import SecurityProfilesRequest, SecurityProfilesRequestDict
from ..models.security_profiles_request_update_security_profile import (
    SecurityProfilesRequestUpdateSecurityProfile,
    SecurityProfilesRequestUpdateSecurityProfileDict,
)
from ..models.update_security_profile_response import UpdateSecurityProfileResponse
from ..server.server import Server


class SecurityProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityProfilesWithRawResponse(client, server, auth)

    def attach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Associates a Device
        Defender security profile with a thing group or this account. Each thing group or account can have up to five
        security profiles associated with it. Requires permission to access the AttachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is attached.
            security_profile_target_arn: The ARN of the target (thing group) to which the security profile is attached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException VersionConflictException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | VersionConflictException | LimitExceededException | InternalFailureException
                | RawError``."""
        return unwrap(
            self._with_raw_response.attach_security_profile(
                security_profile_name, security_profile_target_arn, request_options=request_options
            ),
        )

    def create_security_profile(
        self,
        security_profile_name: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Creates a Device
        Defender security profile. Requires permission to access the CreateSecurityProfile action.

        Args:
            security_profile_name: The name you are giving to the security profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.create_security_profile(
                security_profile_name, body=body, request_options=request_options
            ),
        )

    def delete_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender security profile. Requires permission to access the DeleteSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile to be deleted.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_security_profile(
                security_profile_name, expected_version=expected_version, request_options=request_options
            ),
        )

    def describe_security_profile(
        self, security_profile_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender security profile. Requires permission to access the DescribeSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_security_profile(security_profile_name, request_options=request_options)
        )

    def detach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Disassociates a Device
        Defender security profile from a thing group or from this account. Requires permission to access the
        DetachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is detached.
            security_profile_target_arn: The ARN of the thing group from which the security profile is detached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.detach_security_profile(
                security_profile_name, security_profile_target_arn, request_options=request_options
            ),
        )

    def list_security_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        dimension_name: str | None = None,
        metric_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles you've created. You can filter security profiles by dimension or custom metric.
        Requires permission to access the ListSecurityProfiles action. dimensionName and metricName cannot be used in
        the same request.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            dimension_name: A filter to limit results to the security profiles that use the defined dimension. Cannot be
                used with metricName
            metric_name: The name of the custom metric. Cannot be used with dimensionName.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_security_profiles(
                next_token=next_token,
                max_results=max_results,
                dimension_name=dimension_name,
                metric_name=metric_name,
                request_options=request_options,
            ),
        )

    def list_targets_for_security_profile(
        self,
        security_profile_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTargetsForSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the targets (thing
        groups) associated with a given Device Defender security profile. Requires permission to access the
        ListTargetsForSecurityProfile action.

        Args:
            security_profile_name: The security profile.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_targets_for_security_profile(
                security_profile_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender security profile. Requires permission to access the UpdateSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile you want to update.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                VersionConflictException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                VersionConflictException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.update_security_profile(
                security_profile_name, expected_version=expected_version, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SecurityProfilesWithRawResponse:
        return self._with_raw_response


class AsyncSecurityProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityProfilesWithRawResponse(client, server, auth)

    async def attach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Associates a Device
        Defender security profile with a thing group or this account. Each thing group or account can have up to five
        security profiles associated with it. Requires permission to access the AttachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is attached.
            security_profile_target_arn: The ARN of the target (thing group) to which the security profile is attached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException VersionConflictException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | VersionConflictException | LimitExceededException | InternalFailureException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.attach_security_profile(
                security_profile_name, security_profile_target_arn, request_options=request_options
            ),
        )

    async def create_security_profile(
        self,
        security_profile_name: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Creates a Device
        Defender security profile. Requires permission to access the CreateSecurityProfile action.

        Args:
            security_profile_name: The name you are giving to the security profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_security_profile(
                security_profile_name, body=body, request_options=request_options
            ),
        )

    async def delete_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender security profile. Requires permission to access the DeleteSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile to be deleted.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_security_profile(
                security_profile_name, expected_version=expected_version, request_options=request_options
            ),
        )

    async def describe_security_profile(
        self, security_profile_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender security profile. Requires permission to access the DescribeSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_security_profile(
                security_profile_name, request_options=request_options
            ),
        )

    async def detach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Disassociates a Device
        Defender security profile from a thing group or from this account. Requires permission to access the
        DetachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is detached.
            security_profile_target_arn: The ARN of the thing group from which the security profile is detached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.detach_security_profile(
                security_profile_name, security_profile_target_arn, request_options=request_options
            ),
        )

    async def list_security_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        dimension_name: str | None = None,
        metric_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles you've created. You can filter security profiles by dimension or custom metric.
        Requires permission to access the ListSecurityProfiles action. dimensionName and metricName cannot be used in
        the same request.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            dimension_name: A filter to limit results to the security profiles that use the defined dimension. Cannot be
                used with metricName
            metric_name: The name of the custom metric. Cannot be used with dimensionName.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_security_profiles(
                next_token=next_token,
                max_results=max_results,
                dimension_name=dimension_name,
                metric_name=metric_name,
                request_options=request_options,
            ),
        )

    async def list_targets_for_security_profile(
        self,
        security_profile_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTargetsForSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the targets (thing
        groups) associated with a given Device Defender security profile. Requires permission to access the
        ListTargetsForSecurityProfile action.

        Args:
            security_profile_name: The security profile.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_targets_for_security_profile(
                security_profile_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSecurityProfileResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender security profile. Requires permission to access the UpdateSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile you want to update.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                VersionConflictException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                VersionConflictException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_security_profile(
                security_profile_name, expected_version=expected_version, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSecurityProfilesWithRawResponse:
        return self._with_raw_response


class SecurityProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Associates a Device
        Defender security profile with a thing group or this account. Each thing group or account can have up to five
        security profiles associated with it. Requires permission to access the AttachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is attached.
            security_profile_target_arn: The ARN of the target (thing group) to which the security profile is attached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/security-profiles/{securityProfileName}/targets"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[str]("securityProfileTargetArn", security_profile_target_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=attach_security_profile_error_mapper,
            request_options=request_options,
        )

    def create_security_profile(
        self,
        security_profile_name: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Creates a Device
        Defender security profile. Requires permission to access the CreateSecurityProfile action.

        Args:
            security_profile_name: The name you are giving to the security profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SecurityProfilesRequest | SecurityProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSecurityProfileResponse],
            error_mapper=create_security_profile_error_mapper,
            request_options=request_options,
        )

    def delete_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender security profile. Requires permission to access the DeleteSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile to be deleted.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_security_profile_error_mapper,
            request_options=request_options,
        )

    def describe_security_profile(
        self, security_profile_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender security profile. Requires permission to access the DescribeSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSecurityProfileResponse],
            error_mapper=describe_security_profile_error_mapper,
            request_options=request_options,
        )

    def detach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DetachSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Disassociates a Device
        Defender security profile from a thing group or from this account. Requires permission to access the
        DetachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is detached.
            security_profile_target_arn: The ARN of the thing group from which the security profile is detached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/security-profiles/{securityProfileName}/targets"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[str]("securityProfileTargetArn", security_profile_target_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=detach_security_profile_error_mapper,
            request_options=request_options,
        )

    def list_security_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        dimension_name: str | None = None,
        metric_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesResponse, ListSecurityProfilesErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles you've created. You can filter security profiles by dimension or custom metric.
        Requires permission to access the ListSecurityProfiles action. dimensionName and metricName cannot be used in
        the same request.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            dimension_name: A filter to limit results to the security profiles that use the defined dimension. Cannot be
                used with metricName
            metric_name: The name of the custom metric. Cannot be used with dimensionName.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("dimensionName", dimension_name),
                param[str | None]("metricName", metric_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSecurityProfilesResponse],
            error_mapper=list_security_profiles_error_mapper,
            request_options=request_options,
        )

    def list_targets_for_security_profile(
        self,
        security_profile_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTargetsForSecurityProfileResponse, ListTargetsForSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the targets (thing
        groups) associated with a given Device Defender security profile. Requires permission to access the
        ListTargetsForSecurityProfile action.

        Args:
            security_profile_name: The security profile.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles/{securityProfileName}/targets"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTargetsForSecurityProfileResponse],
            error_mapper=list_targets_for_security_profile_error_mapper,
            request_options=request_options,
        )

    def update_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSecurityProfileResponse, UpdateSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender security profile. Requires permission to access the UpdateSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile you want to update.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSecurityProfileResponse],
            error_mapper=update_security_profile_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Associates a Device
        Defender security profile with a thing group or this account. Each thing group or account can have up to five
        security profiles associated with it. Requires permission to access the AttachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is attached.
            security_profile_target_arn: The ARN of the target (thing group) to which the security profile is attached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/security-profiles/{securityProfileName}/targets"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[str]("securityProfileTargetArn", security_profile_target_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=attach_security_profile_error_mapper,
            request_options=request_options,
        )

    async def create_security_profile(
        self,
        security_profile_name: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Creates a Device
        Defender security profile. Requires permission to access the CreateSecurityProfile action.

        Args:
            security_profile_name: The name you are giving to the security profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SecurityProfilesRequest | SecurityProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSecurityProfileResponse],
            error_mapper=create_security_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender security profile. Requires permission to access the DeleteSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile to be deleted.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_security_profile_error_mapper,
            request_options=request_options,
        )

    async def describe_security_profile(
        self, security_profile_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender security profile. Requires permission to access the DescribeSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSecurityProfileResponse],
            error_mapper=describe_security_profile_error_mapper,
            request_options=request_options,
        )

    async def detach_security_profile(
        self,
        security_profile_name: str,
        security_profile_target_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DetachSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Disassociates a Device
        Defender security profile from a thing group or from this account. Requires permission to access the
        DetachSecurityProfile action.

        Args:
            security_profile_name: The security profile that is detached.
            security_profile_target_arn: The ARN of the thing group from which the security profile is detached.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/security-profiles/{securityProfileName}/targets"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[str]("securityProfileTargetArn", security_profile_target_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=detach_security_profile_error_mapper,
            request_options=request_options,
        )

    async def list_security_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        dimension_name: str | None = None,
        metric_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesResponse, ListSecurityProfilesErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles you've created. You can filter security profiles by dimension or custom metric.
        Requires permission to access the ListSecurityProfiles action. dimensionName and metricName cannot be used in
        the same request.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            dimension_name: A filter to limit results to the security profiles that use the defined dimension. Cannot be
                used with metricName
            metric_name: The name of the custom metric. Cannot be used with dimensionName.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("dimensionName", dimension_name),
                param[str | None]("metricName", metric_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSecurityProfilesResponse],
            error_mapper=list_security_profiles_error_mapper,
            request_options=request_options,
        )

    async def list_targets_for_security_profile(
        self,
        security_profile_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTargetsForSecurityProfileResponse, ListTargetsForSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the targets (thing
        groups) associated with a given Device Defender security profile. Requires permission to access the
        ListTargetsForSecurityProfile action.

        Args:
            security_profile_name: The security profile.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles/{securityProfileName}/targets"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTargetsForSecurityProfileResponse],
            error_mapper=list_targets_for_security_profile_error_mapper,
            request_options=request_options,
        )

    async def update_security_profile(
        self,
        security_profile_name: str,
        *,
        expected_version: int | None = None,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSecurityProfileResponse, UpdateSecurityProfileErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender security profile. Requires permission to access the UpdateSecurityProfile action.

        Args:
            security_profile_name: The name of the security profile you want to update.
            expected_version: The expected version of the security profile. A new version is generated whenever the
                security profile is updated. If you specify a value that is different from the actual version, a
                VersionConflictException is thrown.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/security-profiles/{securityProfileName}"),
            path_params=[param[str]("securityProfileName", security_profile_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSecurityProfileResponse],
            error_mapper=update_security_profile_error_mapper,
            request_options=request_options,
        )
