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
from ..errors.put_verification_state_on_violation_error import (
    PutVerificationStateOnViolationErrorBody,
    put_verification_state_on_violation_error_mapper,
)
from ..models.violations_verification_state_request import (
    ViolationsVerificationStateRequest,
    ViolationsVerificationStateRequestDict,
)
from ..server.server import Server


class Violations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ViolationsWithRawResponse(client, server, auth)

    def put_verification_state_on_violation(
        self,
        violation_id: str,
        *,
        body: ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Set a verification state
        and provide a description of that verification state on a violation (detect alarm).

        Args:
            violation_id: The violation ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.put_verification_state_on_violation(
                violation_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ViolationsWithRawResponse:
        return self._with_raw_response


class AsyncViolations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncViolationsWithRawResponse(client, server, auth)

    async def put_verification_state_on_violation(
        self,
        violation_id: str,
        *,
        body: ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Set a verification state
        and provide a description of that verification state on a violation (detect alarm).

        Args:
            violation_id: The violation ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_verification_state_on_violation(
                violation_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncViolationsWithRawResponse:
        return self._with_raw_response


class ViolationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_verification_state_on_violation(
        self,
        violation_id: str,
        *,
        body: ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutVerificationStateOnViolationErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Set a verification state
        and provide a description of that verification state on a violation (detect alarm).

        Args:
            violation_id: The violation ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/violations/verification-state/{violationId}"),
            path_params=[param[str]("violationId", violation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_verification_state_on_violation_error_mapper,
            request_options=request_options,
        )


class AsyncViolationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_verification_state_on_violation(
        self,
        violation_id: str,
        *,
        body: ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutVerificationStateOnViolationErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Set a verification state
        and provide a description of that verification state on a violation (detect alarm).

        Args:
            violation_id: The violation ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/violations/verification-state/{violationId}"),
            path_params=[param[str]("violationId", violation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_verification_state_on_violation_error_mapper,
            request_options=request_options,
        )
