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
from ..errors.get_behavior_model_training_summaries_error import (
    GetBehaviorModelTrainingSummariesErrorBody,
    get_behavior_model_training_summaries_error_mapper,
)
from ..models.get_behavior_model_training_summaries_response import GetBehaviorModelTrainingSummariesResponse
from ..server.server import Server


class BehaviorModelTraining:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BehaviorModelTrainingWithRawResponse(client, server, auth)

    def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBehaviorModelTrainingSummariesResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Returns a Device
        Defender's ML Detect Security Profile training model's status. Requires permission to access the
        GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_behavior_model_training_summaries(
                security_profile_name=security_profile_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> BehaviorModelTrainingWithRawResponse:
        return self._with_raw_response


class AsyncBehaviorModelTraining:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBehaviorModelTrainingWithRawResponse(client, server, auth)

    async def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBehaviorModelTrainingSummariesResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Returns a Device
        Defender's ML Detect Security Profile training model's status. Requires permission to access the
        GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_behavior_model_training_summaries(
                security_profile_name=security_profile_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBehaviorModelTrainingWithRawResponse:
        return self._with_raw_response


class BehaviorModelTrainingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBehaviorModelTrainingSummariesResponse, GetBehaviorModelTrainingSummariesErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Returns a Device
        Defender's ML Detect Security Profile training model's status. Requires permission to access the
        GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/behavior-model-training/summaries"),
            query_params=[
                param[str | None]("securityProfileName", security_profile_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBehaviorModelTrainingSummariesResponse],
            error_mapper=get_behavior_model_training_summaries_error_mapper,
            request_options=request_options,
        )


class AsyncBehaviorModelTrainingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBehaviorModelTrainingSummariesResponse, GetBehaviorModelTrainingSummariesErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Returns a Device
        Defender's ML Detect Security Profile training model's status. Requires permission to access the
        GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/behavior-model-training/summaries"),
            query_params=[
                param[str | None]("securityProfileName", security_profile_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBehaviorModelTrainingSummariesResponse],
            error_mapper=get_behavior_model_training_summaries_error_mapper,
            request_options=request_options,
        )
