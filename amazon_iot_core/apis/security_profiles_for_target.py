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
from ..errors.list_security_profiles_for_target_error import (
    ListSecurityProfilesForTargetErrorBody,
    list_security_profiles_for_target_error_mapper,
)
from ..models.list_security_profiles_for_target_response import ListSecurityProfilesForTargetResponse
from ..server.server import Server


class SecurityProfilesForTarget:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityProfilesForTargetWithRawResponse(client, server, auth)

    def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesForTargetResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles attached to a target (thing group). Requires permission to access the
        ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_security_profiles_for_target(
                security_profile_target_arn,
                next_token=next_token,
                max_results=max_results,
                recursive=recursive,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> SecurityProfilesForTargetWithRawResponse:
        return self._with_raw_response


class AsyncSecurityProfilesForTarget:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityProfilesForTargetWithRawResponse(client, server, auth)

    async def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesForTargetResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles attached to a target (thing group). Requires permission to access the
        ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_security_profiles_for_target(
                security_profile_target_arn,
                next_token=next_token,
                max_results=max_results,
                recursive=recursive,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSecurityProfilesForTargetWithRawResponse:
        return self._with_raw_response


class SecurityProfilesForTargetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesForTargetResponse, ListSecurityProfilesForTargetErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles attached to a target (thing group). Requires permission to access the
        ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles-for-target"),
            query_params=[
                param[str]("securityProfileTargetArn", security_profile_target_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("recursive", recursive),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSecurityProfilesForTargetResponse],
            error_mapper=list_security_profiles_for_target_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityProfilesForTargetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesForTargetResponse, ListSecurityProfilesForTargetErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the Device
        Defender security profiles attached to a target (thing group). Requires permission to access the
        ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles-for-target"),
            query_params=[
                param[str]("securityProfileTargetArn", security_profile_target_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("recursive", recursive),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSecurityProfilesForTargetResponse],
            error_mapper=list_security_profiles_for_target_error_mapper,
            request_options=request_options,
        )
