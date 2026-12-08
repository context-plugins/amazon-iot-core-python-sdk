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
from ..errors.validate_security_profile_behaviors_error import (
    ValidateSecurityProfileBehaviorsErrorBody,
    validate_security_profile_behaviors_error_mapper,
)
from ..models.security_profile_behaviors_validate_request import (
    SecurityProfileBehaviorsValidateRequest,
    SecurityProfileBehaviorsValidateRequestDict,
)
from ..models.validate_security_profile_behaviors_response import ValidateSecurityProfileBehaviorsResponse
from ..server.server import Server


class SecurityProfileBehaviors:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityProfileBehaviorsWithRawResponse(client, server, auth)

    def validate_security_profile_behaviors(
        self,
        *,
        body: SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ValidateSecurityProfileBehaviorsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Validates a Device
        Defender security profile behaviors specification. Requires permission to access the
        ValidateSecurityProfileBehaviors action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.validate_security_profile_behaviors(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SecurityProfileBehaviorsWithRawResponse:
        return self._with_raw_response


class AsyncSecurityProfileBehaviors:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityProfileBehaviorsWithRawResponse(client, server, auth)

    async def validate_security_profile_behaviors(
        self,
        *,
        body: SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ValidateSecurityProfileBehaviorsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Validates a Device
        Defender security profile behaviors specification. Requires permission to access the
        ValidateSecurityProfileBehaviors action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.validate_security_profile_behaviors(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSecurityProfileBehaviorsWithRawResponse:
        return self._with_raw_response


class SecurityProfileBehaviorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def validate_security_profile_behaviors(
        self,
        *,
        body: SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidateSecurityProfileBehaviorsResponse, ValidateSecurityProfileBehaviorsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Validates a Device
        Defender security profile behaviors specification. Requires permission to access the
        ValidateSecurityProfileBehaviors action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/security-profile-behaviors/validate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ValidateSecurityProfileBehaviorsResponse],
            error_mapper=validate_security_profile_behaviors_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityProfileBehaviorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def validate_security_profile_behaviors(
        self,
        *,
        body: SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidateSecurityProfileBehaviorsResponse, ValidateSecurityProfileBehaviorsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Validates a Device
        Defender security profile behaviors specification. Requires permission to access the
        ValidateSecurityProfileBehaviors action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/security-profile-behaviors/validate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ValidateSecurityProfileBehaviorsResponse],
            error_mapper=validate_security_profile_behaviors_error_mapper,
            request_options=request_options,
        )
