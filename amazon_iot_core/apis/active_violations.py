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
from ..errors.list_active_violations_error import ListActiveViolationsErrorBody, list_active_violations_error_mapper
from ..models.enums.behavior_criteria_type import BehaviorCriteriaTypeOrStr
from ..models.enums.verification_state_list_active_violations import VerificationStateListActiveViolationsOrStr
from ..models.list_active_violations_response import ListActiveViolationsResponse
from ..server.server import Server


class ActiveViolations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ActiveViolationsWithRawResponse(client, server, auth)

    def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateListActiveViolationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListActiveViolationsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the active
        violations for a given Device Defender security profile. Requires permission to access the ListActiveViolations
        action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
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
            self._with_raw_response.list_active_violations(
                thing_name=thing_name,
                security_profile_name=security_profile_name,
                behavior_criteria_type=behavior_criteria_type,
                list_suppressed_alerts=list_suppressed_alerts,
                verification_state=verification_state,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ActiveViolationsWithRawResponse:
        return self._with_raw_response


class AsyncActiveViolations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncActiveViolationsWithRawResponse(client, server, auth)

    async def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateListActiveViolationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListActiveViolationsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the active
        violations for a given Device Defender security profile. Requires permission to access the ListActiveViolations
        action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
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
            await self._with_raw_response.list_active_violations(
                thing_name=thing_name,
                security_profile_name=security_profile_name,
                behavior_criteria_type=behavior_criteria_type,
                list_suppressed_alerts=list_suppressed_alerts,
                verification_state=verification_state,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncActiveViolationsWithRawResponse:
        return self._with_raw_response


class ActiveViolationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateListActiveViolationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListActiveViolationsResponse, ListActiveViolationsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the active
        violations for a given Device Defender security profile. Requires permission to access the ListActiveViolations
        action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/active-violations"),
            query_params=[
                param[str | None]("thingName", thing_name),
                param[str | None]("securityProfileName", security_profile_name),
                param[BehaviorCriteriaTypeOrStr | None]("behaviorCriteriaType", behavior_criteria_type),
                param[bool | None]("listSuppressedAlerts", list_suppressed_alerts),
                param[VerificationStateListActiveViolationsOrStr | None]("verificationState", verification_state),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListActiveViolationsResponse],
            error_mapper=list_active_violations_error_mapper,
            request_options=request_options,
        )


class AsyncActiveViolationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateListActiveViolationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListActiveViolationsResponse, ListActiveViolationsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists the active
        violations for a given Device Defender security profile. Requires permission to access the ListActiveViolations
        action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/active-violations"),
            query_params=[
                param[str | None]("thingName", thing_name),
                param[str | None]("securityProfileName", security_profile_name),
                param[BehaviorCriteriaTypeOrStr | None]("behaviorCriteriaType", behavior_criteria_type),
                param[bool | None]("listSuppressedAlerts", list_suppressed_alerts),
                param[VerificationStateListActiveViolationsOrStr | None]("verificationState", verification_state),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListActiveViolationsResponse],
            error_mapper=list_active_violations_error_mapper,
            request_options=request_options,
        )
