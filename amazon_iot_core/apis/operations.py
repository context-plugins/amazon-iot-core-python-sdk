from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.associate_multicast_group_with_fuota_task2_error import (
    AssociateMulticastGroupWithFuotaTask2ErrorBody,
    associate_multicast_group_with_fuota_task2_error_mapper,
)
from ..errors.associate_sbom_with_package_version_error import (
    AssociateSbomWithPackageVersionErrorBody,
    associate_sbom_with_package_version_error_mapper,
)
from ..errors.associate_wireless_device_with_fuota_task_error import (
    AssociateWirelessDeviceWithFuotaTaskErrorBody,
    associate_wireless_device_with_fuota_task_error_mapper,
)
from ..errors.associate_wireless_device_with_multicast_group_error import (
    AssociateWirelessDeviceWithMulticastGroupErrorBody,
    associate_wireless_device_with_multicast_group_error_mapper,
)
from ..errors.close_tunnel_error import CloseTunnelErrorBody, close_tunnel_error_mapper
from ..errors.delete_connection_error import DeleteConnectionErrorBody, delete_connection_error_mapper
from ..errors.delete_v2_logging_level_error import DeleteV2LoggingLevelErrorBody, delete_v2_logging_level_error_mapper
from ..errors.deregister_wireless_device_error import (
    DeregisterWirelessDeviceErrorBody,
    deregister_wireless_device_error_mapper,
)
from ..errors.describe_encryption_configuration_error import (
    DescribeEncryptionConfigurationErrorBody,
    describe_encryption_configuration_error_mapper,
)
from ..errors.describe_tunnel_error import DescribeTunnelErrorBody, describe_tunnel_error_mapper
from ..errors.disassociate_sbom_from_package_version_error import (
    DisassociateSbomFromPackageVersionErrorBody,
    disassociate_sbom_from_package_version_error_mapper,
)
from ..errors.get_connection_error import GetConnectionErrorBody, get_connection_error_mapper
from ..errors.get_event_configuration_by_resource_types_error import (
    GetEventConfigurationByResourceTypesErrorBody,
    get_event_configuration_by_resource_types_error_mapper,
)
from ..errors.get_metric_configuration_error import (
    GetMetricConfigurationErrorBody,
    get_metric_configuration_error_mapper,
)
from ..errors.get_metrics_error import GetMetricsErrorBody, get_metrics_error_mapper
from ..errors.get_package_configuration_error import (
    GetPackageConfigurationErrorBody,
    get_package_configuration_error_mapper,
)
from ..errors.get_position_error import GetPositionErrorBody, get_position_error_mapper
from ..errors.get_position_estimate_error import GetPositionEstimateErrorBody, get_position_estimate_error_mapper
from ..errors.get_resource_position_error import GetResourcePositionErrorBody, get_resource_position_error_mapper
from ..errors.get_retained_message_error import GetRetainedMessageErrorBody, get_retained_message_error_mapper
from ..errors.get_service_endpoint_error import GetServiceEndpointErrorBody, get_service_endpoint_error_mapper
from ..errors.get_suite_run_report_error import GetSuiteRunReportErrorBody, get_suite_run_report_error_mapper
from ..errors.get_thing_connectivity_data_error import (
    GetThingConnectivityDataErrorBody,
    get_thing_connectivity_data_error_mapper,
)
from ..errors.get_v2_logging_options_error import GetV2LoggingOptionsErrorBody, get_v2_logging_options_error_mapper
from ..errors.get_wireless_device_statistics_error import (
    GetWirelessDeviceStatisticsErrorBody,
    get_wireless_device_statistics_error_mapper,
)
from ..errors.get_wireless_gateway_firmware_information_error import (
    GetWirelessGatewayFirmwareInformationErrorBody,
    get_wireless_gateway_firmware_information_error_mapper,
)
from ..errors.get_wireless_gateway_statistics_error import (
    GetWirelessGatewayStatisticsErrorBody,
    get_wireless_gateway_statistics_error_mapper,
)
from ..errors.list_named_shadows_for_thing_error import (
    ListNamedShadowsForThingErrorBody,
    list_named_shadows_for_thing_error_mapper,
)
from ..errors.list_retained_messages_error import ListRetainedMessagesErrorBody, list_retained_messages_error_mapper
from ..errors.list_sbom_validation_results_error import (
    ListSbomValidationResultsErrorBody,
    list_sbom_validation_results_error_mapper,
)
from ..errors.list_subscriptions_error import ListSubscriptionsErrorBody, list_subscriptions_error_mapper
from ..errors.list_thing_principals_v2_error import (
    ListThingPrincipalsV2ErrorBody,
    list_thing_principals_v2_error_mapper,
)
from ..errors.list_v2_logging_levels_error import ListV2LoggingLevelsErrorBody, list_v2_logging_levels_error_mapper
from ..errors.list_wireless_device_import_tasks_error import (
    ListWirelessDeviceImportTasksErrorBody,
    list_wireless_device_import_tasks_error_mapper,
)
from ..errors.open_tunnel_error import OpenTunnelErrorBody, open_tunnel_error_mapper
from ..errors.publish_error import PublishErrorBody, publish_error_mapper
from ..errors.rotate_tunnel_access_token_error import (
    RotateTunnelAccessTokenErrorBody,
    rotate_tunnel_access_token_error_mapper,
)
from ..errors.send_direct_message_error import SendDirectMessageErrorBody, send_direct_message_error_mapper
from ..errors.set_v2_logging_level_error import SetV2LoggingLevelErrorBody, set_v2_logging_level_error_mapper
from ..errors.set_v2_logging_options_error import SetV2LoggingOptionsErrorBody, set_v2_logging_options_error_mapper
from ..errors.start_bulk_associate_wireless_device_with_multicast_group_error import (
    StartBulkAssociateWirelessDeviceWithMulticastGroupErrorBody,
    start_bulk_associate_wireless_device_with_multicast_group_error_mapper,
)
from ..errors.start_bulk_disassociate_wireless_device_from_multicast_group_error import (
    StartBulkDisassociateWirelessDeviceFromMulticastGroupErrorBody,
    start_bulk_disassociate_wireless_device_from_multicast_group_error_mapper,
)
from ..errors.start_single_wireless_device_import_task_error import (
    StartSingleWirelessDeviceImportTaskErrorBody,
    start_single_wireless_device_import_task_error_mapper,
)
from ..errors.stop_suite_run_error import StopSuiteRunErrorBody, stop_suite_run_error_mapper
from ..errors.test_wireless_device_error import TestWirelessDeviceErrorBody, test_wireless_device_error_mapper
from ..errors.update_encryption_configuration_error import (
    UpdateEncryptionConfigurationErrorBody,
    update_encryption_configuration_error_mapper,
)
from ..errors.update_event_configuration_by_resource_types_error import (
    UpdateEventConfigurationByResourceTypesErrorBody,
    update_event_configuration_by_resource_types_error_mapper,
)
from ..errors.update_metric_configuration_error import (
    UpdateMetricConfigurationErrorBody,
    update_metric_configuration_error_mapper,
)
from ..errors.update_package_configuration_error import (
    UpdatePackageConfigurationErrorBody,
    update_package_configuration_error_mapper,
)
from ..errors.update_position_error import UpdatePositionErrorBody, update_position_error_mapper
from ..errors.update_resource_position_error import (
    UpdateResourcePositionErrorBody,
    update_resource_position_error_mapper,
)
from ..models.associate_sbom_with_package_version_response import AssociateSbomWithPackageVersionResponse
from ..models.describe_encryption_configuration_response import DescribeEncryptionConfigurationResponse
from ..models.encryption_configuration_request import EncryptionConfigurationRequest, EncryptionConfigurationRequestDict
from ..models.enums.resource_type_aws_io_t_operations_api import ResourceTypeAwsIoTOperationsApiOrStr
from ..models.enums.service_type_get_service_endpoint import ServiceTypeGetServiceEndpointOrStr
from ..models.enums.target_type_variant_qipmwb import TargetTypeVariantQipmwbOrStr
from ..models.enums.thing_principal_type_list_thing_principals_v2 import ThingPrincipalTypeListThingPrincipalsV2OrStr
from ..models.enums.validation_result_list_sbom_validation_results import ValidationResultListSbomValidationResultsOrStr
from ..models.enums.wireless_device_type import WirelessDeviceTypeOrStr
from ..models.enums.x_amz_mqtt5_payload_format_indicator import XAmzMqtt5PayloadFormatIndicatorOrStr
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_describe_tunnel import XAmzTargetDescribeTunnelOrStr
from ..models.enums.x_amz_target_list_tunnels import XAmzTargetListTunnelsOrStr
from ..models.enums.x_amz_target_open_tunnel import XAmzTargetOpenTunnelOrStr
from ..models.enums.x_amz_target_rotate_tunnel_access_token import XAmzTargetRotateTunnelAccessTokenOrStr
from ..models.fuota_tasks_multicast_group_request import (
    FuotaTasksMulticastGroupRequest,
    FuotaTasksMulticastGroupRequestDict,
)
from ..models.fuota_tasks_wireless_device_request import (
    FuotaTasksWirelessDeviceRequest,
    FuotaTasksWirelessDeviceRequestDict,
)
from ..models.get_connection_response import GetConnectionResponse
from ..models.get_event_configuration_by_resource_types_response import (
    GetEventConfigurationByResourceTypesResponse,
    GetEventConfigurationByResourceTypesResponseDict,
)
from ..models.get_metric_configuration_response import (
    GetMetricConfigurationResponse,
    GetMetricConfigurationResponseDict,
)
from ..models.get_metrics_response import GetMetricsResponse
from ..models.get_package_configuration_response import (
    GetPackageConfigurationResponse,
    GetPackageConfigurationResponseDict,
)
from ..models.get_position_estimate_response import GetPositionEstimateResponse
from ..models.get_position_response import GetPositionResponse
from ..models.get_resource_position_response import GetResourcePositionResponse
from ..models.get_retained_message_response import GetRetainedMessageResponse
from ..models.get_service_endpoint_response import GetServiceEndpointResponse
from ..models.get_suite_run_report_response import GetSuiteRunReportResponse
from ..models.get_thing_connectivity_data_response import GetThingConnectivityDataResponse
from ..models.get_v2_logging_options_response import GetV2LoggingOptionsResponse
from ..models.get_wireless_device_statistics_response import GetWirelessDeviceStatisticsResponse
from ..models.get_wireless_gateway_firmware_information_response import GetWirelessGatewayFirmwareInformationResponse
from ..models.get_wireless_gateway_statistics_response import GetWirelessGatewayStatisticsResponse
from ..models.list_named_shadows_for_thing_response import ListNamedShadowsForThingResponse
from ..models.list_retained_messages_response import ListRetainedMessagesResponse
from ..models.list_sbom_validation_results_response import ListSbomValidationResultsResponse
from ..models.list_subscriptions_response import ListSubscriptionsResponse
from ..models.list_thing_principals_v2_response import ListThingPrincipalsV2Response
from ..models.list_v2_logging_levels_response import ListV2LoggingLevelsResponse
from ..models.list_wireless_device_import_tasks_response import ListWirelessDeviceImportTasksResponse
from ..models.metrics_request import MetricsRequest, MetricsRequestDict
from ..models.multicast_groups_bulk_request import MulticastGroupsBulkRequest, MulticastGroupsBulkRequestDict
from ..models.multicast_groups_wireless_device_request import (
    MulticastGroupsWirelessDeviceRequest,
    MulticastGroupsWirelessDeviceRequestDict,
)
from ..models.packages_versions_sbom_request import PackagesVersionsSbomRequest, PackagesVersionsSbomRequestDict
from ..models.position_estimate_request import PositionEstimateRequest, PositionEstimateRequestDict
from ..models.positions_request import PositionsRequest, PositionsRequestDict
from ..models.send_direct_message_response import SendDirectMessageResponse
from ..models.start_single_wireless_device_import_task_response import StartSingleWirelessDeviceImportTaskResponse
from ..models.test_wireless_device_response import TestWirelessDeviceResponse
from ..models.things_connectivity_data_request import ThingsConnectivityDataRequest, ThingsConnectivityDataRequestDict
from ..models.v2_logging_level_request import V2LoggingLevelRequest, V2LoggingLevelRequestDict
from ..models.v2_logging_options_request import V2LoggingOptionsRequest, V2LoggingOptionsRequestDict
from ..models.wireless_single_device_import_task_request import (
    WirelessSingleDeviceImportTaskRequest,
    WirelessSingleDeviceImportTaskRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_multicast_group_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a multicast group with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_multicast_group_with_fuota_task2(
                id_, body=body, request_options=request_options
            ),
        )

    def associate_sbom_with_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsSbomRequest | PackagesVersionsSbomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateSbomWithPackageVersionResponse:
        """Associates the selected software bill of materials (SBOM) with a specific software package version. Requires
        permission to access the AssociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException; ValidationException ``error`` is ``ThrottlingException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | InternalServerException
                | RawError``."""
        return unwrap(
            self._with_raw_response.associate_sbom_with_package_version(
                package_name, version_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    def associate_wireless_device_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_wireless_device_with_fuota_task(
                id_, body=body, request_options=request_options
            ),
        )

    def associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_wireless_device_with_multicast_group(
                id_, body=body, request_options=request_options
            ),
        )

    def close_tunnel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Closes a tunnel identified by the unique tunnel id. When a CloseTunnel request is received, we close the
        WebSocket connections between the client and proxy server so no data can be transmitted. Requires permission to
        access the CloseTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.close_tunnel(x_amz_target, request_options=request_options))

    def delete_connection(
        self,
        client_id: str,
        *,
        clean_session: bool | None = None,
        prevent_will_message: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Disconnects a connected MQTT client from Amazon Web Services IoT Core. When you disconnect a client, Amazon
        Web Services IoT Core closes the client's network connection and optionally cleans the session state. Requires
        permission to access the DeleteConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to disconnect. The client ID can't start with a dollar
                sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain characters that are
                not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8 characters.
            clean_session: Specifies whether to remove the client's persistent session state when disconnecting. Set to
                TRUE to delete all session information, including subscriptions and queued messages. Set to FALSE to
                preserve the session state for persistent sessions. For clean sessions this parameter will be ignored.
                By default, this is set to FALSE (preserves the session state).
            prevent_will_message: Controls if Amazon Web Services IoT Core publishes the client's Last Will and
                Testament (LWT) message upon disconnection. Set to TRUE to prevent publishing the LWT message. Set to
                FALSE to ensure that LWT is published. By default, this is set to FALSE (LWT message is published).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalFailureException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | ForbiddenException |
                ResourceNotFoundException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_connection(
                client_id,
                clean_session=clean_session,
                prevent_will_message=prevent_will_message,
                request_options=request_options,
            ),
        )

    def delete_v2_logging_level(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_v2_logging_level(target_type, target_name, request_options=request_options)
        )

    def deregister_wireless_device(
        self,
        identifier: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deregister a wireless device from AWS IoT Wireless.

        Args:
            identifier: The identifier of the wireless device to deregister from AWS IoT Wireless.
            wireless_device_type: The type of wireless device to deregister from AWS IoT Wireless, which can be LoRaWAN
                or Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.deregister_wireless_device(
                identifier, wireless_device_type=wireless_device_type, request_options=request_options
            ),
        )

    def describe_encryption_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeEncryptionConfigurationResponse:
        """Retrieves the encryption configuration for resources and data of your Amazon Web Services account in Amazon
        Web Services IoT Core. For more information, see Data encryption at rest in the Amazon Web Services IoT Core
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_encryption_configuration(request_options=request_options))

    def describe_tunnel(
        self, x_amz_target: XAmzTargetDescribeTunnelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a tunnel identified by the unique tunnel id. Requires permission to access the
        DescribeTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_tunnel(x_amz_target, request_options=request_options))

    def disassociate_sbom_from_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates the selected software bill of materials (SBOM) from a specific software package version.
        Requires permission to access the DisassociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_sbom_from_package_version(
                package_name, version_name, client_token=client_token, request_options=request_options
            ),
        )

    def get_connection(
        self,
        client_id: str,
        *,
        include_socket_information: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConnectionResponse:
        """Retrieves connection information for the specified MQTT client. Requires permission to access the
        GetConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to retrieve connection information. The client ID can't
                start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            include_socket_information: Specifies if socket information (sourcePort, targetPort, sourceIp, targetIp)
                should be included in the GetConnection response. Set to TRUE to include socket information. Set to
                FALSE to omit socket information. By default, this is set to FALSE. See the developer guide for how to
                authorize this parameter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalFailureException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | ForbiddenException |
                ResourceNotFoundException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.get_connection(
                client_id, include_socket_information=include_socket_information, request_options=request_options
            ),
        )

    def get_event_configuration_by_resource_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEventConfigurationByResourceTypesResponse:
        """Get the event configuration based on resource types.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_event_configuration_by_resource_types(request_options=request_options)
        )

    def get_metric_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMetricConfigurationResponse:
        """Get the metric configuration status for this AWS account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_metric_configuration(request_options=request_options))

    def get_metrics(
        self,
        *,
        body: MetricsRequest | MetricsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMetricsResponse:
        """Get the summary metrics for this AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_metrics(body=body, request_options=request_options))

    def get_package_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPackageConfigurationResponse:
        """Gets information about the specified software package's configuration. Requires permission to access the
        GetPackageConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ``error`` is ``ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_package_configuration(request_options=request_options))

    def get_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPositionResponse:
        """Get the position information for a given resource. This action is no longer supported. Calls to retrieve the
        position information should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to retrieve the position information.
            resource_type: Resource type of the resource for which position information is retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_position(resource_identifier, resource_type, request_options=request_options)
        )

    def get_position_estimate(
        self,
        *,
        body: PositionEstimateRequest | PositionEstimateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPositionEstimateResponse:
        """Get estimated position information as a payload in GeoJSON format. The payload measurement data is resolved
        using solvers that are provided by third-party vendors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_position_estimate(body=body, request_options=request_options))

    def get_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourcePositionResponse:
        """Get the position information for a given wireless device or a wireless gateway resource. The position
        information uses the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is retrieved. It can be
                the wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is retrieved, which can be a wireless
                device or a wireless gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_position(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    def get_retained_message(
        self, topic: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRetainedMessageResponse:
        """Gets the details of a single retained message for the specified topic. This action returns the message
        payload of the retained message, which can incur messaging costs. To list only the topic names of the retained
        messages, call ListRetainedMessages. Requires permission to access the GetRetainedMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing - Messaging.

        Args:
            topic: The topic name of the retained message to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                MethodNotAllowedException | ThrottlingException | InternalFailureException | ServiceUnavailableException
                | RawError``."""
        return unwrap(self._with_raw_response.get_retained_message(topic, request_options=request_options))

    def get_service_endpoint(
        self,
        *,
        service_type: ServiceTypeGetServiceEndpointOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetServiceEndpointResponse:
        """Gets the account-specific endpoint for Configuration and Update Server (CUPS) protocol or LoRaWAN Network
        Server (LNS) connections.

        Args:
            service_type: The service type for which to get endpoint information about. Can be CUPS for the
                Configuration and Update Server endpoint, or LNS for the LoRaWAN Network Server endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_service_endpoint(service_type=service_type, request_options=request_options)
        )

    def get_suite_run_report(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSuiteRunReportResponse:
        """Gets a report download link for a successful Device Advisor qualifying test suite run. Requires permission to
        access the GetSuiteRunReport action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            suite_run_id: Suite run ID of the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_suite_run_report(
                suite_definition_id, suite_run_id, request_options=request_options
            ),
        )

    def get_thing_connectivity_data(
        self,
        thing_name: str,
        *,
        body: ThingsConnectivityDataRequest | ThingsConnectivityDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetThingConnectivityDataResponse:
        """Retrieves the live connectivity status per device. If a device has never connected to IoT Core or was
        disconnected for more than 1 hour before fleet indexing's thingConnectivityIndexingMode was enabled, the
        response will have the connected field set to false with no additional session details.

        Args:
            thing_name: The name of your IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidRequestException; ThrottlingException InternalFailureException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``IndexNotReadyException | UnauthorizedException | ResourceNotFoundException | InternalFailureException
                | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_thing_connectivity_data(thing_name, body=body, request_options=request_options)
        )

    def get_v2_logging_options(
        self, *, verbose: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetV2LoggingOptionsResponse:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException NotConfiguredException ServiceUnavailableException ``error`` is
                ``NotConfiguredException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_v2_logging_options(verbose=verbose, request_options=request_options))

    def get_wireless_device_statistics(
        self, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWirelessDeviceStatisticsResponse:
        """Gets operating information about a wireless device.

        Args:
            wireless_device_id: The ID of the wireless device for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_wireless_device_statistics(wireless_device_id, request_options=request_options)
        )

    def get_wireless_gateway_firmware_information(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayFirmwareInformationResponse:
        """Gets the firmware version and other information about a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_wireless_gateway_firmware_information(id_, request_options=request_options)
        )

    def get_wireless_gateway_statistics(
        self, wireless_gateway_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayStatisticsResponse:
        """Gets operating information about a wireless gateway.

        Args:
            wireless_gateway_id: The ID of the wireless gateway for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_wireless_gateway_statistics(
                wireless_gateway_id, request_options=request_options
            ),
        )

    def list_named_shadows_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNamedShadowsForThingResponse:
        """Lists the shadows for the specified thing. Requires permission to access the ListNamedShadowsForThing action.

        Args:
            thing_name: The name of the thing.
            next_token: The token to retrieve the next set of results.
            page_size: The result page size.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                MethodNotAllowedException | ThrottlingException | InternalFailureException | ServiceUnavailableException
                | RawError``."""
        return unwrap(
            self._with_raw_response.list_named_shadows_for_thing(
                thing_name, next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def list_retained_messages(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRetainedMessagesResponse:
        """Lists summary information about the retained messages stored for the account. This action returns only the
        topic names of the retained messages. It doesn't return any message payloads. Although this action doesn't
        return a message payload, it can still incur messaging costs. To get the message payload of a retained message,
        call GetRetainedMessage with the topic name of the retained message. Requires permission to access the
        ListRetainedMessages action. For more information about messaging costs, see Amazon Web Services IoT Core
        pricing - Messaging.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ServiceUnavailableException ThrottlingException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | MethodNotAllowedException | ThrottlingException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_retained_messages(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_sbom_validation_results(
        self,
        package_name: str,
        version_name: str,
        *,
        validation_result: ValidationResultListSbomValidationResultsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSbomValidationResultsResponse:
        """The validation results for all software bill of materials (SBOM) attached to a specific software package
        version. Requires permission to access the ListSbomValidationResults action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            validation_result: The end result of the
            max_results: The maximum number of results to return at one time.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_sbom_validation_results(
                package_name,
                version_name,
                validation_result=validation_result,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_subscriptions(
        self,
        client_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubscriptionsResponse:
        """Returns a list of all subscriptions for MQTT clients with active sessions, including offline clients with
        persistent sessions. Requires permission to access the ListSubscriptions action.

        Args:
            client_id: The unique identifier of the MQTT client to list subscriptions for. The client ID can't start
                with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of subscriptions to return in a single request. By default, this is set to
                20.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalFailureException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | ForbiddenException |
                ResourceNotFoundException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_subscriptions(
                client_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_thing_principals_v2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingPrincipalsV2Response:
        """Lists the principals associated with the specified thing. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all principals, including both the EXCLUSIVE_THING and
                NON_EXCLUSIVE_THING attachment types. EXCLUSIVE_THING - Attaches the specified principal to the
                specified thing, exclusively. The thing will be the only thing that’s attached to the principal.
                NON_EXCLUSIVE_THING - Attaches the specified principal to the specified thing. Multiple things can be
                attached to the principal.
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
            self._with_raw_response.list_thing_principals_v2(
                thing_name,
                next_token=next_token,
                max_results=max_results,
                thing_principal_type=thing_principal_type,
                request_options=request_options,
            ),
        )

    def list_tunnels(
        self, x_amz_target: XAmzTargetListTunnelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List all tunnels for an Amazon Web Services account. Tunnels are listed by creation time in descending order,
        newer tunnels will be listed before older tunnels. Requires permission to access the ListTunnels action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tunnels(x_amz_target, request_options=request_options))

    def list_v2_logging_levels(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListV2LoggingLevelsResponse:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException NotConfiguredException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | NotConfiguredException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_v2_logging_levels(
                target_type=target_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_wireless_device_import_tasks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWirelessDeviceImportTasksResponse:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_wireless_device_import_tasks(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def open_tunnel(
        self, x_amz_target: XAmzTargetOpenTunnelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new tunnel, and returns two client access tokens for clients to use to connect to the IoT Secure
        Tunneling proxy server. Requires permission to access the OpenTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.open_tunnel(x_amz_target, request_options=request_options))

    def publish(
        self,
        topic: str,
        *,
        qos: int | None = None,
        retain: bool | None = None,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        message_expiry: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Publishes an MQTT message. Requires permission to access the Publish action. For more information about MQTT
        messages, see MQTT Protocol in the IoT Developer Guide. For more information about messaging costs, see Amazon
        Web Services IoT Core pricing - Messaging.

        Args:
            topic: The name of the MQTT topic.
            qos: The Quality of Service (QoS) level. The default QoS level is 0.
            retain: A Boolean value that determines whether to set the RETAIN flag when the message is published.
                Setting the RETAIN flag causes the message to be retained and sent to new subscribers to the topic.
                Valid values: true | false Default value: false
            content_type_query: A UTF-8 encoded string that describes the content of the publishing message.
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic is used to describe the topic which the receiver should publish to as part of the request-response
                flow. The topic must not contain wildcard characters.
            message_expiry: A user-defined integer value that represents the message expiry interval in seconds. If
                absent, the message doesn't expire. For more information about the limits of messageExpiry, see Amazon
                Web Services IoT Core message broker and protocol limits and quotas from the Amazon Web Services
                Reference Guide.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don’t use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. The following example userProperties
                parameter is a JSON string which represents two User Properties. Note that it needs to be
                base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException ThrottlingException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                MethodNotAllowedException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.publish(
                topic,
                qos=qos,
                retain=retain,
                content_type_query=content_type_query,
                response_topic=response_topic,
                message_expiry=message_expiry,
                x_amz_mqtt5_user_properties=x_amz_mqtt5_user_properties,
                x_amz_mqtt5_payload_format_indicator=x_amz_mqtt5_payload_format_indicator,
                x_amz_mqtt5_correlation_data=x_amz_mqtt5_correlation_data,
                body=body,
                request_options=request_options,
            ),
        )

    def rotate_tunnel_access_token(
        self,
        x_amz_target: XAmzTargetRotateTunnelAccessTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Revokes the current client access token (CAT) and returns new CAT for clients to use when reconnecting to
        secure tunneling to access the same tunnel. Requires permission to access the RotateTunnelAccessToken action.
        Rotating the CAT doesn't extend the tunnel duration. For example, say the tunnel duration is 12 hours and the
        tunnel has already been open for 4 hours. When you rotate the access tokens, the new tokens that are generated
        can only be used for the remaining 8 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rotate_tunnel_access_token(x_amz_target, request_options=request_options))

    def send_direct_message(
        self,
        client_id: str,
        topic: str,
        *,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        confirmation: bool | None = None,
        timeout: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendDirectMessageResponse:
        """Sends an MQTT message directly to a specific client identified by its client ID. SendDirectMessage targets a
        single client ID. The receiving client does not need to subscribe to the topic, but the receiver's policy must
        allow iot:Receive on the specified topic. Requires permission to access the SendDirectMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing.

        Args:
            client_id: The unique identifier of the MQTT client to send the message to. Client IDs must not exceed 128
                characters and can't start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded)
                when they contain characters that are not valid in HTTP requests, such as spaces, forward slashes (/),
                and UTF-8 characters. For more information, see Amazon Web Services IoT Core message broker and protocol
                limits and quotas.
            topic: The topic of the outbound MQTT Publish message to the receiving client. For more information, see
                Amazon Web Services IoT Core message broker and protocol limits and quotas.
            content_type_query: The MQTT5 content type property forwarded to the receiving client (for example,
                application/json).
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic describes the topic which the receiver should publish to as part of the request-response flow. The
                topic must not contain wildcard characters. For more information, see Amazon Web Services IoT Core
                message broker and protocol limits and quotas.
            confirmation: A Boolean value that specifies whether to wait for delivery confirmation from the receiving
                client. When set to true, the API delivers the message at QoS 1 and waits for the client to send a
                delivery confirmation (PUBACK) before returning a successful response. If delivery confirmation is not
                received within the specified timeout period, the API returns HTTP 504. When set to false, the API
                delivers the message at QoS 0 and returns after Amazon Web Services IoT Core attempts to deliver the
                message. Valid values: true | false Default value: false
            timeout: An integer that represents the maximum time, in seconds, to wait for a delivery confirmation
                (PUBACK) from the receiving client after the message has been delivered. This parameter is only used
                when confirmation is set to true. If confirmation is false, this parameter is ignored. The total API
                response time may be higher than this value due to internal processing. Set your HTTP client timeout to
                a value greater than this parameter. Valid range: 1 to 15 seconds. Default value: 5 seconds.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don't use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. For MQTT 3.1.1 clients, user properties are
                silently dropped. The following example userProperties parameter is a JSON string which represents two
                User Properties. Note that it needs to be base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GatewayTimeoutException InternalFailureException InvalidRequestException
                RequestEntityTooLargeException ResourceNotFoundException ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ForbiddenException |
                ResourceNotFoundException | RequestEntityTooLargeException | ThrottlingException |
                InternalFailureException | GatewayTimeoutException | RawError``."""
        return unwrap(
            self._with_raw_response.send_direct_message(
                client_id,
                topic,
                content_type_query=content_type_query,
                response_topic=response_topic,
                confirmation=confirmation,
                timeout=timeout,
                x_amz_mqtt5_user_properties=x_amz_mqtt5_user_properties,
                x_amz_mqtt5_payload_format_indicator=x_amz_mqtt5_payload_format_indicator,
                x_amz_mqtt5_correlation_data=x_amz_mqtt5_correlation_data,
                body=body,
                request_options=request_options,
            ),
        )

    def set_v2_logging_level(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException LimitExceededException NotConfiguredException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | NotConfiguredException |
                LimitExceededException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.set_v2_logging_level(body=body, request_options=request_options))

    def set_v2_logging_options(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.set_v2_logging_options(body=body, request_options=request_options))

    def start_bulk_associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a bulk association of all qualifying wireless devices with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_bulk_associate_wireless_device_with_multicast_group(
                id_, body=body, request_options=request_options
            ),
        )

    def start_bulk_disassociate_wireless_device_from_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a bulk disassociatin of all qualifying wireless devices from a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_bulk_disassociate_wireless_device_from_multicast_group(
                id_, body=body, request_options=request_options
            ),
        )

    def start_single_wireless_device_import_task(
        self,
        *,
        body: WirelessSingleDeviceImportTaskRequest | WirelessSingleDeviceImportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartSingleWirelessDeviceImportTaskResponse:
        """Start import task for a single wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_single_wireless_device_import_task(body=body, request_options=request_options)
        )

    def stop_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a Device Advisor test suite run that is currently running. Requires permission to access the
        StopSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite run to be stopped.
            suite_run_id: Suite run ID of the test suite run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_suite_run(suite_definition_id, suite_run_id, request_options=request_options)
        )

    def test_wireless_device(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TestWirelessDeviceResponse:
        """Simulates a provisioned device by sending an uplink data payload of Hello.

        Args:
            id_: The ID of the wireless device to test.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.test_wireless_device(id_, request_options=request_options))

    def update_encryption_configuration(
        self,
        *,
        body: EncryptionConfigurationRequest | EncryptionConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the encryption configuration. By default, Amazon Web Services IoT Core encrypts your data at rest
        using Amazon Web Services owned keys. Amazon Web Services IoT Core also supports symmetric customer managed keys
        from Key Management Service (KMS). With customer managed keys, you create, own, and manage the KMS keys in your
        Amazon Web Services account. Before using this API, you must set up permissions for Amazon Web Services IoT Core
        to access KMS. For more information, see Data encryption at rest in the Amazon Web Services IoT Core Developer
        Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_encryption_configuration(body=body, request_options=request_options)
        )

    def update_event_configuration_by_resource_types(
        self,
        *,
        body: (
            GetEventConfigurationByResourceTypesResponse | GetEventConfigurationByResourceTypesResponseDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the event configuration based on resource types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_event_configuration_by_resource_types(
                body=body, request_options=request_options
            ),
        )

    def update_metric_configuration(
        self,
        *,
        body: GetMetricConfigurationResponse | GetMetricConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the summary metric configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_metric_configuration(body=body, request_options=request_options))

    def update_package_configuration(
        self,
        *,
        client_token: str | None = None,
        body: GetPackageConfigurationResponse | GetPackageConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the software package configuration. Requires permission to access the UpdatePackageConfiguration and
        iam:PassRole actions.

        Args:
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_package_configuration(
                client_token=client_token, body=body, request_options=request_options
            ),
        )

    def update_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: PositionsRequest | PositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the position information of a resource. This action is no longer supported. Calls to update the
        position information should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier of the resource for which position is updated.
            resource_type: Resource type of the resource for which position is updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_position(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    def update_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the position information of a given wireless device or a wireless gateway resource. The position
        coordinates are based on the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is updated. It can be the
                wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is updated, which can be a wireless
                device or a wireless gateway.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_resource_position(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_multicast_group_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a multicast group with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_multicast_group_with_fuota_task2(
                id_, body=body, request_options=request_options
            ),
        )

    async def associate_sbom_with_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsSbomRequest | PackagesVersionsSbomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateSbomWithPackageVersionResponse:
        """Associates the selected software bill of materials (SBOM) with a specific software package version. Requires
        permission to access the AssociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException; ValidationException ``error`` is ``ThrottlingException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | InternalServerException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_sbom_with_package_version(
                package_name, version_name, client_token=client_token, body=body, request_options=request_options
            ),
        )

    async def associate_wireless_device_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_wireless_device_with_fuota_task(
                id_, body=body, request_options=request_options
            ),
        )

    async def associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_wireless_device_with_multicast_group(
                id_, body=body, request_options=request_options
            ),
        )

    async def close_tunnel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Closes a tunnel identified by the unique tunnel id. When a CloseTunnel request is received, we close the
        WebSocket connections between the client and proxy server so no data can be transmitted. Requires permission to
        access the CloseTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.close_tunnel(x_amz_target, request_options=request_options))

    async def delete_connection(
        self,
        client_id: str,
        *,
        clean_session: bool | None = None,
        prevent_will_message: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Disconnects a connected MQTT client from Amazon Web Services IoT Core. When you disconnect a client, Amazon
        Web Services IoT Core closes the client's network connection and optionally cleans the session state. Requires
        permission to access the DeleteConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to disconnect. The client ID can't start with a dollar
                sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain characters that are
                not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8 characters.
            clean_session: Specifies whether to remove the client's persistent session state when disconnecting. Set to
                TRUE to delete all session information, including subscriptions and queued messages. Set to FALSE to
                preserve the session state for persistent sessions. For clean sessions this parameter will be ignored.
                By default, this is set to FALSE (preserves the session state).
            prevent_will_message: Controls if Amazon Web Services IoT Core publishes the client's Last Will and
                Testament (LWT) message upon disconnection. Set to TRUE to prevent publishing the LWT message. Set to
                FALSE to ensure that LWT is published. By default, this is set to FALSE (LWT message is published).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalFailureException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | ForbiddenException |
                ResourceNotFoundException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_connection(
                client_id,
                clean_session=clean_session,
                prevent_will_message=prevent_will_message,
                request_options=request_options,
            ),
        )

    async def delete_v2_logging_level(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_v2_logging_level(
                target_type, target_name, request_options=request_options
            ),
        )

    async def deregister_wireless_device(
        self,
        identifier: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deregister a wireless device from AWS IoT Wireless.

        Args:
            identifier: The identifier of the wireless device to deregister from AWS IoT Wireless.
            wireless_device_type: The type of wireless device to deregister from AWS IoT Wireless, which can be LoRaWAN
                or Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_wireless_device(
                identifier, wireless_device_type=wireless_device_type, request_options=request_options
            ),
        )

    async def describe_encryption_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeEncryptionConfigurationResponse:
        """Retrieves the encryption configuration for resources and data of your Amazon Web Services account in Amazon
        Web Services IoT Core. For more information, see Data encryption at rest in the Amazon Web Services IoT Core
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.describe_encryption_configuration(request_options=request_options))

    async def describe_tunnel(
        self, x_amz_target: XAmzTargetDescribeTunnelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a tunnel identified by the unique tunnel id. Requires permission to access the
        DescribeTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_tunnel(x_amz_target, request_options=request_options))

    async def disassociate_sbom_from_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates the selected software bill of materials (SBOM) from a specific software package version.
        Requires permission to access the DisassociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_sbom_from_package_version(
                package_name, version_name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_connection(
        self,
        client_id: str,
        *,
        include_socket_information: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConnectionResponse:
        """Retrieves connection information for the specified MQTT client. Requires permission to access the
        GetConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to retrieve connection information. The client ID can't
                start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            include_socket_information: Specifies if socket information (sourcePort, targetPort, sourceIp, targetIp)
                should be included in the GetConnection response. Set to TRUE to include socket information. Set to
                FALSE to omit socket information. By default, this is set to FALSE. See the developer guide for how to
                authorize this parameter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalFailureException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | ForbiddenException |
                ResourceNotFoundException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_connection(
                client_id, include_socket_information=include_socket_information, request_options=request_options
            ),
        )

    async def get_event_configuration_by_resource_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEventConfigurationByResourceTypesResponse:
        """Get the event configuration based on resource types.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_event_configuration_by_resource_types(request_options=request_options)
        )

    async def get_metric_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMetricConfigurationResponse:
        """Get the metric configuration status for this AWS account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_metric_configuration(request_options=request_options))

    async def get_metrics(
        self,
        *,
        body: MetricsRequest | MetricsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMetricsResponse:
        """Get the summary metrics for this AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_metrics(body=body, request_options=request_options))

    async def get_package_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPackageConfigurationResponse:
        """Gets information about the specified software package's configuration. Requires permission to access the
        GetPackageConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ``error`` is ``ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_package_configuration(request_options=request_options))

    async def get_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPositionResponse:
        """Get the position information for a given resource. This action is no longer supported. Calls to retrieve the
        position information should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to retrieve the position information.
            resource_type: Resource type of the resource for which position information is retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_position(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    async def get_position_estimate(
        self,
        *,
        body: PositionEstimateRequest | PositionEstimateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPositionEstimateResponse:
        """Get estimated position information as a payload in GeoJSON format. The payload measurement data is resolved
        using solvers that are provided by third-party vendors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_position_estimate(body=body, request_options=request_options))

    async def get_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourcePositionResponse:
        """Get the position information for a given wireless device or a wireless gateway resource. The position
        information uses the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is retrieved. It can be
                the wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is retrieved, which can be a wireless
                device or a wireless gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_position(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    async def get_retained_message(
        self, topic: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRetainedMessageResponse:
        """Gets the details of a single retained message for the specified topic. This action returns the message
        payload of the retained message, which can incur messaging costs. To list only the topic names of the retained
        messages, call ListRetainedMessages. Requires permission to access the GetRetainedMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing - Messaging.

        Args:
            topic: The topic name of the retained message to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                MethodNotAllowedException | ThrottlingException | InternalFailureException | ServiceUnavailableException
                | RawError``."""
        return unwrap(await self._with_raw_response.get_retained_message(topic, request_options=request_options))

    async def get_service_endpoint(
        self,
        *,
        service_type: ServiceTypeGetServiceEndpointOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetServiceEndpointResponse:
        """Gets the account-specific endpoint for Configuration and Update Server (CUPS) protocol or LoRaWAN Network
        Server (LNS) connections.

        Args:
            service_type: The service type for which to get endpoint information about. Can be CUPS for the
                Configuration and Update Server endpoint, or LNS for the LoRaWAN Network Server endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_service_endpoint(
                service_type=service_type, request_options=request_options
            ),
        )

    async def get_suite_run_report(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSuiteRunReportResponse:
        """Gets a report download link for a successful Device Advisor qualifying test suite run. Requires permission to
        access the GetSuiteRunReport action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            suite_run_id: Suite run ID of the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_suite_run_report(
                suite_definition_id, suite_run_id, request_options=request_options
            ),
        )

    async def get_thing_connectivity_data(
        self,
        thing_name: str,
        *,
        body: ThingsConnectivityDataRequest | ThingsConnectivityDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetThingConnectivityDataResponse:
        """Retrieves the live connectivity status per device. If a device has never connected to IoT Core or was
        disconnected for more than 1 hour before fleet indexing's thingConnectivityIndexingMode was enabled, the
        response will have the connected field set to false with no additional session details.

        Args:
            thing_name: The name of your IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidRequestException; ThrottlingException InternalFailureException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``IndexNotReadyException | UnauthorizedException | ResourceNotFoundException | InternalFailureException
                | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_thing_connectivity_data(
                thing_name, body=body, request_options=request_options
            ),
        )

    async def get_v2_logging_options(
        self, *, verbose: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetV2LoggingOptionsResponse:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException NotConfiguredException ServiceUnavailableException ``error`` is
                ``NotConfiguredException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v2_logging_options(verbose=verbose, request_options=request_options)
        )

    async def get_wireless_device_statistics(
        self, wireless_device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWirelessDeviceStatisticsResponse:
        """Gets operating information about a wireless device.

        Args:
            wireless_device_id: The ID of the wireless device for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_wireless_device_statistics(
                wireless_device_id, request_options=request_options
            ),
        )

    async def get_wireless_gateway_firmware_information(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayFirmwareInformationResponse:
        """Gets the firmware version and other information about a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_wireless_gateway_firmware_information(
                id_, request_options=request_options
            ),
        )

    async def get_wireless_gateway_statistics(
        self, wireless_gateway_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayStatisticsResponse:
        """Gets operating information about a wireless gateway.

        Args:
            wireless_gateway_id: The ID of the wireless gateway for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_wireless_gateway_statistics(
                wireless_gateway_id, request_options=request_options
            ),
        )

    async def list_named_shadows_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNamedShadowsForThingResponse:
        """Lists the shadows for the specified thing. Requires permission to access the ListNamedShadowsForThing action.

        Args:
            thing_name: The name of the thing.
            next_token: The token to retrieve the next set of results.
            page_size: The result page size.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                MethodNotAllowedException | ThrottlingException | InternalFailureException | ServiceUnavailableException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.list_named_shadows_for_thing(
                thing_name, next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def list_retained_messages(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRetainedMessagesResponse:
        """Lists summary information about the retained messages stored for the account. This action returns only the
        topic names of the retained messages. It doesn't return any message payloads. Although this action doesn't
        return a message payload, it can still incur messaging costs. To get the message payload of a retained message,
        call GetRetainedMessage with the topic name of the retained message. Requires permission to access the
        ListRetainedMessages action. For more information about messaging costs, see Amazon Web Services IoT Core
        pricing - Messaging.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ServiceUnavailableException ThrottlingException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | MethodNotAllowedException | ThrottlingException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_retained_messages(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_sbom_validation_results(
        self,
        package_name: str,
        version_name: str,
        *,
        validation_result: ValidationResultListSbomValidationResultsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSbomValidationResultsResponse:
        """The validation results for all software bill of materials (SBOM) attached to a specific software package
        version. Requires permission to access the ListSbomValidationResults action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            validation_result: The end result of the
            max_results: The maximum number of results to return at one time.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_sbom_validation_results(
                package_name,
                version_name,
                validation_result=validation_result,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_subscriptions(
        self,
        client_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubscriptionsResponse:
        """Returns a list of all subscriptions for MQTT clients with active sessions, including offline clients with
        persistent sessions. Requires permission to access the ListSubscriptions action.

        Args:
            client_id: The unique identifier of the MQTT client to list subscriptions for. The client ID can't start
                with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of subscriptions to return in a single request. By default, this is set to
                20.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalFailureException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | ForbiddenException |
                ResourceNotFoundException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_subscriptions(
                client_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_thing_principals_v2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingPrincipalsV2Response:
        """Lists the principals associated with the specified thing. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all principals, including both the EXCLUSIVE_THING and
                NON_EXCLUSIVE_THING attachment types. EXCLUSIVE_THING - Attaches the specified principal to the
                specified thing, exclusively. The thing will be the only thing that’s attached to the principal.
                NON_EXCLUSIVE_THING - Attaches the specified principal to the specified thing. Multiple things can be
                attached to the principal.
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
            await self._with_raw_response.list_thing_principals_v2(
                thing_name,
                next_token=next_token,
                max_results=max_results,
                thing_principal_type=thing_principal_type,
                request_options=request_options,
            ),
        )

    async def list_tunnels(
        self, x_amz_target: XAmzTargetListTunnelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """List all tunnels for an Amazon Web Services account. Tunnels are listed by creation time in descending order,
        newer tunnels will be listed before older tunnels. Requires permission to access the ListTunnels action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tunnels(x_amz_target, request_options=request_options))

    async def list_v2_logging_levels(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListV2LoggingLevelsResponse:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException NotConfiguredException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | NotConfiguredException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_v2_logging_levels(
                target_type=target_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_wireless_device_import_tasks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWirelessDeviceImportTasksResponse:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_wireless_device_import_tasks(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def open_tunnel(
        self, x_amz_target: XAmzTargetOpenTunnelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new tunnel, and returns two client access tokens for clients to use to connect to the IoT Secure
        Tunneling proxy server. Requires permission to access the OpenTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.open_tunnel(x_amz_target, request_options=request_options))

    async def publish(
        self,
        topic: str,
        *,
        qos: int | None = None,
        retain: bool | None = None,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        message_expiry: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Publishes an MQTT message. Requires permission to access the Publish action. For more information about MQTT
        messages, see MQTT Protocol in the IoT Developer Guide. For more information about messaging costs, see Amazon
        Web Services IoT Core pricing - Messaging.

        Args:
            topic: The name of the MQTT topic.
            qos: The Quality of Service (QoS) level. The default QoS level is 0.
            retain: A Boolean value that determines whether to set the RETAIN flag when the message is published.
                Setting the RETAIN flag causes the message to be retained and sent to new subscribers to the topic.
                Valid values: true | false Default value: false
            content_type_query: A UTF-8 encoded string that describes the content of the publishing message.
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic is used to describe the topic which the receiver should publish to as part of the request-response
                flow. The topic must not contain wildcard characters.
            message_expiry: A user-defined integer value that represents the message expiry interval in seconds. If
                absent, the message doesn't expire. For more information about the limits of messageExpiry, see Amazon
                Web Services IoT Core message broker and protocol limits and quotas from the Amazon Web Services
                Reference Guide.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don’t use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. The following example userProperties
                parameter is a JSON string which represents two User Properties. Note that it needs to be
                base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException ThrottlingException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                MethodNotAllowedException | ThrottlingException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.publish(
                topic,
                qos=qos,
                retain=retain,
                content_type_query=content_type_query,
                response_topic=response_topic,
                message_expiry=message_expiry,
                x_amz_mqtt5_user_properties=x_amz_mqtt5_user_properties,
                x_amz_mqtt5_payload_format_indicator=x_amz_mqtt5_payload_format_indicator,
                x_amz_mqtt5_correlation_data=x_amz_mqtt5_correlation_data,
                body=body,
                request_options=request_options,
            ),
        )

    async def rotate_tunnel_access_token(
        self,
        x_amz_target: XAmzTargetRotateTunnelAccessTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Revokes the current client access token (CAT) and returns new CAT for clients to use when reconnecting to
        secure tunneling to access the same tunnel. Requires permission to access the RotateTunnelAccessToken action.
        Rotating the CAT doesn't extend the tunnel duration. For example, say the tunnel duration is 12 hours and the
        tunnel has already been open for 4 hours. When you rotate the access tokens, the new tokens that are generated
        can only be used for the remaining 8 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.rotate_tunnel_access_token(x_amz_target, request_options=request_options)
        )

    async def send_direct_message(
        self,
        client_id: str,
        topic: str,
        *,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        confirmation: bool | None = None,
        timeout: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendDirectMessageResponse:
        """Sends an MQTT message directly to a specific client identified by its client ID. SendDirectMessage targets a
        single client ID. The receiving client does not need to subscribe to the topic, but the receiver's policy must
        allow iot:Receive on the specified topic. Requires permission to access the SendDirectMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing.

        Args:
            client_id: The unique identifier of the MQTT client to send the message to. Client IDs must not exceed 128
                characters and can't start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded)
                when they contain characters that are not valid in HTTP requests, such as spaces, forward slashes (/),
                and UTF-8 characters. For more information, see Amazon Web Services IoT Core message broker and protocol
                limits and quotas.
            topic: The topic of the outbound MQTT Publish message to the receiving client. For more information, see
                Amazon Web Services IoT Core message broker and protocol limits and quotas.
            content_type_query: The MQTT5 content type property forwarded to the receiving client (for example,
                application/json).
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic describes the topic which the receiver should publish to as part of the request-response flow. The
                topic must not contain wildcard characters. For more information, see Amazon Web Services IoT Core
                message broker and protocol limits and quotas.
            confirmation: A Boolean value that specifies whether to wait for delivery confirmation from the receiving
                client. When set to true, the API delivers the message at QoS 1 and waits for the client to send a
                delivery confirmation (PUBACK) before returning a successful response. If delivery confirmation is not
                received within the specified timeout period, the API returns HTTP 504. When set to false, the API
                delivers the message at QoS 0 and returns after Amazon Web Services IoT Core attempts to deliver the
                message. Valid values: true | false Default value: false
            timeout: An integer that represents the maximum time, in seconds, to wait for a delivery confirmation
                (PUBACK) from the receiving client after the message has been delivered. This parameter is only used
                when confirmation is set to true. If confirmation is false, this parameter is ignored. The total API
                response time may be higher than this value due to internal processing. Set your HTTP client timeout to
                a value greater than this parameter. Valid range: 1 to 15 seconds. Default value: 5 seconds.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don't use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. For MQTT 3.1.1 clients, user properties are
                silently dropped. The following example userProperties parameter is a JSON string which represents two
                User Properties. Note that it needs to be base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GatewayTimeoutException InternalFailureException InvalidRequestException
                RequestEntityTooLargeException ResourceNotFoundException ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ForbiddenException |
                ResourceNotFoundException | RequestEntityTooLargeException | ThrottlingException |
                InternalFailureException | GatewayTimeoutException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_direct_message(
                client_id,
                topic,
                content_type_query=content_type_query,
                response_topic=response_topic,
                confirmation=confirmation,
                timeout=timeout,
                x_amz_mqtt5_user_properties=x_amz_mqtt5_user_properties,
                x_amz_mqtt5_payload_format_indicator=x_amz_mqtt5_payload_format_indicator,
                x_amz_mqtt5_correlation_data=x_amz_mqtt5_correlation_data,
                body=body,
                request_options=request_options,
            ),
        )

    async def set_v2_logging_level(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException LimitExceededException NotConfiguredException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | NotConfiguredException |
                LimitExceededException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.set_v2_logging_level(body=body, request_options=request_options))

    async def set_v2_logging_options(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.set_v2_logging_options(body=body, request_options=request_options))

    async def start_bulk_associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a bulk association of all qualifying wireless devices with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_bulk_associate_wireless_device_with_multicast_group(
                id_, body=body, request_options=request_options
            ),
        )

    async def start_bulk_disassociate_wireless_device_from_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a bulk disassociatin of all qualifying wireless devices from a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_bulk_disassociate_wireless_device_from_multicast_group(
                id_, body=body, request_options=request_options
            ),
        )

    async def start_single_wireless_device_import_task(
        self,
        *,
        body: WirelessSingleDeviceImportTaskRequest | WirelessSingleDeviceImportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartSingleWirelessDeviceImportTaskResponse:
        """Start import task for a single wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_single_wireless_device_import_task(
                body=body, request_options=request_options
            ),
        )

    async def stop_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a Device Advisor test suite run that is currently running. Requires permission to access the
        StopSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite run to be stopped.
            suite_run_id: Suite run ID of the test suite run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_suite_run(
                suite_definition_id, suite_run_id, request_options=request_options
            ),
        )

    async def test_wireless_device(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TestWirelessDeviceResponse:
        """Simulates a provisioned device by sending an uplink data payload of Hello.

        Args:
            id_: The ID of the wireless device to test.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.test_wireless_device(id_, request_options=request_options))

    async def update_encryption_configuration(
        self,
        *,
        body: EncryptionConfigurationRequest | EncryptionConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the encryption configuration. By default, Amazon Web Services IoT Core encrypts your data at rest
        using Amazon Web Services owned keys. Amazon Web Services IoT Core also supports symmetric customer managed keys
        from Key Management Service (KMS). With customer managed keys, you create, own, and manage the KMS keys in your
        Amazon Web Services account. Before using this API, you must set up permissions for Amazon Web Services IoT Core
        to access KMS. For more information, see Data encryption at rest in the Amazon Web Services IoT Core Developer
        Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_encryption_configuration(body=body, request_options=request_options)
        )

    async def update_event_configuration_by_resource_types(
        self,
        *,
        body: (
            GetEventConfigurationByResourceTypesResponse | GetEventConfigurationByResourceTypesResponseDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the event configuration based on resource types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_event_configuration_by_resource_types(
                body=body, request_options=request_options
            ),
        )

    async def update_metric_configuration(
        self,
        *,
        body: GetMetricConfigurationResponse | GetMetricConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the summary metric configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_metric_configuration(body=body, request_options=request_options)
        )

    async def update_package_configuration(
        self,
        *,
        client_token: str | None = None,
        body: GetPackageConfigurationResponse | GetPackageConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the software package configuration. Requires permission to access the UpdatePackageConfiguration and
        iam:PassRole actions.

        Args:
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_package_configuration(
                client_token=client_token, body=body, request_options=request_options
            ),
        )

    async def update_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: PositionsRequest | PositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the position information of a resource. This action is no longer supported. Calls to update the
        position information should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier of the resource for which position is updated.
            resource_type: Resource type of the resource for which position is updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_position(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    async def update_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the position information of a given wireless device or a wireless gateway resource. The position
        coordinates are based on the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is updated. It can be the
                wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is updated, which can be a wireless
                device or a wireless gateway.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_resource_position(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_multicast_group_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMulticastGroupWithFuotaTask2ErrorBody]:
        """Associate a multicast group with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-group"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_multicast_group_with_fuota_task2_error_mapper,
            request_options=request_options,
        )

    def associate_sbom_with_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsSbomRequest | PackagesVersionsSbomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateSbomWithPackageVersionResponse, AssociateSbomWithPackageVersionErrorBody]:
        """Associates the selected software bill of materials (SBOM) with a specific software package version. Requires
        permission to access the AssociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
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
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}/sbom"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesVersionsSbomRequest | PackagesVersionsSbomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateSbomWithPackageVersionResponse],
            error_mapper=associate_sbom_with_package_version_error_mapper,
            request_options=request_options,
        )

    def associate_wireless_device_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithFuotaTaskErrorBody]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_fuota_task_error_mapper,
            request_options=request_options,
        )

    def associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithMulticastGroupErrorBody]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/multicast-groups/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_multicast_group_error_mapper,
            request_options=request_options,
        )

    def close_tunnel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CloseTunnelErrorBody]:
        """Closes a tunnel identified by the unique tunnel id. When a CloseTunnel request is received, we close the
        WebSocket connections between the client and proxy server so no data can be transmitted. Requires permission to
        access the CloseTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#CloseTunnel"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=close_tunnel_error_mapper,
            request_options=request_options,
        )

    def delete_connection(
        self,
        client_id: str,
        *,
        clean_session: bool | None = None,
        prevent_will_message: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectionErrorBody]:
        """Disconnects a connected MQTT client from Amazon Web Services IoT Core. When you disconnect a client, Amazon
        Web Services IoT Core closes the client's network connection and optionally cleans the session state. Requires
        permission to access the DeleteConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to disconnect. The client ID can't start with a dollar
                sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain characters that are
                not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8 characters.
            clean_session: Specifies whether to remove the client's persistent session state when disconnecting. Set to
                TRUE to delete all session information, including subscriptions and queued messages. Set to FALSE to
                preserve the session state for persistent sessions. For clean sessions this parameter will be ignored.
                By default, this is set to FALSE (preserves the session state).
            prevent_will_message: Controls if Amazon Web Services IoT Core publishes the client's Last Will and
                Testament (LWT) message upon disconnection. Set to TRUE to prevent publishing the LWT message. Set to
                FALSE to ensure that LWT is published. By default, this is set to FALSE (LWT message is published).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/connections/{clientId}"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[
                param[bool | None]("cleanSession", clean_session),
                param[bool | None]("preventWillMessage", prevent_will_message),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    def delete_v2_logging_level(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteV2LoggingLevelErrorBody]:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr]("targetType", target_type),
                param[str]("targetName", target_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_v2_logging_level_error_mapper,
            request_options=request_options,
        )

    def deregister_wireless_device(
        self,
        identifier: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeregisterWirelessDeviceErrorBody]:
        """Deregister a wireless device from AWS IoT Wireless.

        Args:
            identifier: The identifier of the wireless device to deregister from AWS IoT Wireless.
            wireless_device_type: The type of wireless device to deregister from AWS IoT Wireless, which can be LoRaWAN
                or Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless-devices/{Identifier}/deregister"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[WirelessDeviceTypeOrStr | None]("WirelessDeviceType", wireless_device_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=deregister_wireless_device_error_mapper,
            request_options=request_options,
        )

    def describe_encryption_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEncryptionConfigurationResponse, DescribeEncryptionConfigurationErrorBody]:
        """Retrieves the encryption configuration for resources and data of your Amazon Web Services account in Amazon
        Web Services IoT Core. For more information, see Data encryption at rest in the Amazon Web Services IoT Core
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/encryption-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeEncryptionConfigurationResponse],
            error_mapper=describe_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_tunnel(
        self, x_amz_target: XAmzTargetDescribeTunnelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTunnelErrorBody]:
        """Gets information about a tunnel identified by the unique tunnel id. Requires permission to access the
        DescribeTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeTunnel"),
            headers=[
                param[XAmzTargetDescribeTunnelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_tunnel_error_mapper,
            request_options=request_options,
        )

    def disassociate_sbom_from_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateSbomFromPackageVersionErrorBody]:
        """Disassociates the selected software bill of materials (SBOM) from a specific software package version.
        Requires permission to access the DisassociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}/sbom"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_sbom_from_package_version_error_mapper,
            request_options=request_options,
        )

    def get_connection(
        self,
        client_id: str,
        *,
        include_socket_information: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectionResponse, GetConnectionErrorBody]:
        """Retrieves connection information for the specified MQTT client. Requires permission to access the
        GetConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to retrieve connection information. The client ID can't
                start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            include_socket_information: Specifies if socket information (sourcePort, targetPort, sourceIp, targetIp)
                should be included in the GetConnection response. Set to TRUE to include socket information. Set to
                FALSE to omit socket information. By default, this is set to FALSE. See the developer guide for how to
                authorize this parameter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/connections/{clientId}"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[param[bool | None]("includeSocketInformation", include_socket_information)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectionResponse],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    def get_event_configuration_by_resource_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventConfigurationByResourceTypesResponse, GetEventConfigurationByResourceTypesErrorBody]:
        """Get the event configuration based on resource types.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/event-configurations-resource-types"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEventConfigurationByResourceTypesResponse],
            error_mapper=get_event_configuration_by_resource_types_error_mapper,
            request_options=request_options,
        )

    def get_metric_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMetricConfigurationResponse, GetMetricConfigurationErrorBody]:
        """Get the metric configuration status for this AWS account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/metric-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMetricConfigurationResponse],
            error_mapper=get_metric_configuration_error_mapper,
            request_options=request_options,
        )

    def get_metrics(
        self,
        *,
        body: MetricsRequest | MetricsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetricsResponse, GetMetricsErrorBody]:
        """Get the summary metrics for this AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/metrics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsRequest | MetricsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMetricsResponse],
            error_mapper=get_metrics_error_mapper,
            request_options=request_options,
        )

    def get_package_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPackageConfigurationResponse, GetPackageConfigurationErrorBody]:
        """Gets information about the specified software package's configuration. Requires permission to access the
        GetPackageConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/package-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPackageConfigurationResponse],
            error_mapper=get_package_configuration_error_mapper,
            request_options=request_options,
        )

    def get_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPositionResponse, GetPositionErrorBody]:
        """Get the position information for a given resource. This action is no longer supported. Calls to retrieve the
        position information should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to retrieve the position information.
            resource_type: Resource type of the resource for which position information is retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPositionResponse],
            error_mapper=get_position_error_mapper,
            request_options=request_options,
        )

    def get_position_estimate(
        self,
        *,
        body: PositionEstimateRequest | PositionEstimateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPositionEstimateResponse, GetPositionEstimateErrorBody]:
        """Get estimated position information as a payload in GeoJSON format. The payload measurement data is resolved
        using solvers that are provided by third-party vendors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/position-estimate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PositionEstimateRequest | PositionEstimateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPositionEstimateResponse],
            error_mapper=get_position_estimate_error_mapper,
            request_options=request_options,
        )

    def get_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourcePositionResponse, GetResourcePositionErrorBody]:
        """Get the position information for a given wireless device or a wireless gateway resource. The position
        information uses the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is retrieved. It can be
                the wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is retrieved, which can be a wireless
                device or a wireless gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/resource-positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourcePositionResponse],
            error_mapper=get_resource_position_error_mapper,
            request_options=request_options,
        )

    def get_retained_message(
        self, topic: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRetainedMessageResponse, GetRetainedMessageErrorBody]:
        """Gets the details of a single retained message for the specified topic. This action returns the message
        payload of the retained message, which can incur messaging costs. To list only the topic names of the retained
        messages, call ListRetainedMessages. Requires permission to access the GetRetainedMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing - Messaging.

        Args:
            topic: The topic name of the retained message to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/retainedMessage/{topic}"),
            path_params=[param[str]("topic", topic)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRetainedMessageResponse],
            error_mapper=get_retained_message_error_mapper,
            request_options=request_options,
        )

    def get_service_endpoint(
        self,
        *,
        service_type: ServiceTypeGetServiceEndpointOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetServiceEndpointResponse, GetServiceEndpointErrorBody]:
        """Gets the account-specific endpoint for Configuration and Update Server (CUPS) protocol or LoRaWAN Network
        Server (LNS) connections.

        Args:
            service_type: The service type for which to get endpoint information about. Can be CUPS for the
                Configuration and Update Server endpoint, or LNS for the LoRaWAN Network Server endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/service-endpoint"),
            query_params=[param[ServiceTypeGetServiceEndpointOrStr | None]("serviceType", service_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetServiceEndpointResponse],
            error_mapper=get_service_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_suite_run_report(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSuiteRunReportResponse, GetSuiteRunReportErrorBody]:
        """Gets a report download link for a successful Device Advisor qualifying test suite run. Requires permission to
        access the GetSuiteRunReport action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            suite_run_id: Suite run ID of the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}/report"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id), param[str]("suiteRunId", suite_run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSuiteRunReportResponse],
            error_mapper=get_suite_run_report_error_mapper,
            request_options=request_options,
        )

    def get_thing_connectivity_data(
        self,
        thing_name: str,
        *,
        body: ThingsConnectivityDataRequest | ThingsConnectivityDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetThingConnectivityDataResponse, GetThingConnectivityDataErrorBody]:
        """Retrieves the live connectivity status per device. If a device has never connected to IoT Core or was
        disconnected for more than 1 hour before fleet indexing's thingConnectivityIndexingMode was enabled, the
        response will have the connected field set to false with no additional session details.

        Args:
            thing_name: The name of your IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/things/{thingName}/connectivity-data"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsConnectivityDataRequest | ThingsConnectivityDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetThingConnectivityDataResponse],
            error_mapper=get_thing_connectivity_data_error_mapper,
            request_options=request_options,
        )

    def get_v2_logging_options(
        self, *, verbose: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetV2LoggingOptionsResponse, GetV2LoggingOptionsErrorBody]:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingOptions"),
            query_params=[param[bool | None]("verbose", verbose)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetV2LoggingOptionsResponse],
            error_mapper=get_v2_logging_options_error_mapper,
            request_options=request_options,
        )

    def get_wireless_device_statistics(
        self, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessDeviceStatisticsResponse, GetWirelessDeviceStatisticsErrorBody]:
        """Gets operating information about a wireless device.

        Args:
            wireless_device_id: The ID of the wireless device for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices/{WirelessDeviceId}/statistics"),
            path_params=[param[str]("WirelessDeviceId", wireless_device_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessDeviceStatisticsResponse],
            error_mapper=get_wireless_device_statistics_error_mapper,
            request_options=request_options,
        )

    def get_wireless_gateway_firmware_information(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayFirmwareInformationResponse, GetWirelessGatewayFirmwareInformationErrorBody]:
        """Gets the firmware version and other information about a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Id}/firmware-information"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessGatewayFirmwareInformationResponse],
            error_mapper=get_wireless_gateway_firmware_information_error_mapper,
            request_options=request_options,
        )

    def get_wireless_gateway_statistics(
        self, wireless_gateway_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayStatisticsResponse, GetWirelessGatewayStatisticsErrorBody]:
        """Gets operating information about a wireless gateway.

        Args:
            wireless_gateway_id: The ID of the wireless gateway for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{WirelessGatewayId}/statistics"),
            path_params=[param[str]("WirelessGatewayId", wireless_gateway_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessGatewayStatisticsResponse],
            error_mapper=get_wireless_gateway_statistics_error_mapper,
            request_options=request_options,
        )

    def list_named_shadows_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNamedShadowsForThingResponse, ListNamedShadowsForThingErrorBody]:
        """Lists the shadows for the specified thing. Requires permission to access the ListNamedShadowsForThing action.

        Args:
            thing_name: The name of the thing.
            next_token: The token to retrieve the next set of results.
            page_size: The result page size.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/api/things/shadow/ListNamedShadowsForThing/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNamedShadowsForThingResponse],
            error_mapper=list_named_shadows_for_thing_error_mapper,
            request_options=request_options,
        )

    def list_retained_messages(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRetainedMessagesResponse, ListRetainedMessagesErrorBody]:
        """Lists summary information about the retained messages stored for the account. This action returns only the
        topic names of the retained messages. It doesn't return any message payloads. Although this action doesn't
        return a message payload, it can still incur messaging costs. To get the message payload of a retained message,
        call GetRetainedMessage with the topic name of the retained message. Requires permission to access the
        ListRetainedMessages action. For more information about messaging costs, see Amazon Web Services IoT Core
        pricing - Messaging.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/retainedMessage"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRetainedMessagesResponse],
            error_mapper=list_retained_messages_error_mapper,
            request_options=request_options,
        )

    def list_sbom_validation_results(
        self,
        package_name: str,
        version_name: str,
        *,
        validation_result: ValidationResultListSbomValidationResultsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSbomValidationResultsResponse, ListSbomValidationResultsErrorBody]:
        """The validation results for all software bill of materials (SBOM) attached to a specific software package
        version. Requires permission to access the ListSbomValidationResults action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            validation_result: The end result of the
            max_results: The maximum number of results to return at one time.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}/sbom-validation-results"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[
                param[ValidationResultListSbomValidationResultsOrStr | None]("validationResult", validation_result),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSbomValidationResultsResponse],
            error_mapper=list_sbom_validation_results_error_mapper,
            request_options=request_options,
        )

    def list_subscriptions(
        self,
        client_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionsResponse, ListSubscriptionsErrorBody]:
        """Returns a list of all subscriptions for MQTT clients with active sessions, including offline clients with
        persistent sessions. Requires permission to access the ListSubscriptions action.

        Args:
            client_id: The unique identifier of the MQTT client to list subscriptions for. The client ID can't start
                with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of subscriptions to return in a single request. By default, this is set to
                20.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/connections/{clientId}/subscriptions"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubscriptionsResponse],
            error_mapper=list_subscriptions_error_mapper,
            request_options=request_options,
        )

    def list_thing_principals_v2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsV2Response, ListThingPrincipalsV2ErrorBody]:
        """Lists the principals associated with the specified thing. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all principals, including both the EXCLUSIVE_THING and
                NON_EXCLUSIVE_THING attachment types. EXCLUSIVE_THING - Attaches the specified principal to the
                specified thing, exclusively. The thing will be the only thing that’s attached to the principal.
                NON_EXCLUSIVE_THING - Attaches the specified principal to the specified thing. Multiple things can be
                attached to the principal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/principals-v2"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[ThingPrincipalTypeListThingPrincipalsV2OrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingPrincipalsV2Response],
            error_mapper=list_thing_principals_v2_error_mapper,
            request_options=request_options,
        )

    def list_tunnels(
        self, x_amz_target: XAmzTargetListTunnelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """List all tunnels for an Amazon Web Services account. Tunnels are listed by creation time in descending order,
        newer tunnels will be listed before older tunnels. Requires permission to access the ListTunnels action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListTunnels"),
            headers=[
                param[XAmzTargetListTunnelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_v2_logging_levels(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevelsErrorBody]:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr | None]("targetType", target_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListV2LoggingLevelsResponse],
            error_mapper=list_v2_logging_levels_error_mapper,
            request_options=request_options,
        )

    def list_wireless_device_import_tasks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessDeviceImportTasksResponse, ListWirelessDeviceImportTasksErrorBody]:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_tasks"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWirelessDeviceImportTasksResponse],
            error_mapper=list_wireless_device_import_tasks_error_mapper,
            request_options=request_options,
        )

    def open_tunnel(
        self, x_amz_target: XAmzTargetOpenTunnelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, OpenTunnelErrorBody]:
        """Creates a new tunnel, and returns two client access tokens for clients to use to connect to the IoT Secure
        Tunneling proxy server. Requires permission to access the OpenTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#OpenTunnel"),
            headers=[
                param[XAmzTargetOpenTunnelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=open_tunnel_error_mapper,
            request_options=request_options,
        )

    def publish(
        self,
        topic: str,
        *,
        qos: int | None = None,
        retain: bool | None = None,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        message_expiry: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PublishErrorBody]:
        """Publishes an MQTT message. Requires permission to access the Publish action. For more information about MQTT
        messages, see MQTT Protocol in the IoT Developer Guide. For more information about messaging costs, see Amazon
        Web Services IoT Core pricing - Messaging.

        Args:
            topic: The name of the MQTT topic.
            qos: The Quality of Service (QoS) level. The default QoS level is 0.
            retain: A Boolean value that determines whether to set the RETAIN flag when the message is published.
                Setting the RETAIN flag causes the message to be retained and sent to new subscribers to the topic.
                Valid values: true | false Default value: false
            content_type_query: A UTF-8 encoded string that describes the content of the publishing message.
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic is used to describe the topic which the receiver should publish to as part of the request-response
                flow. The topic must not contain wildcard characters.
            message_expiry: A user-defined integer value that represents the message expiry interval in seconds. If
                absent, the message doesn't expire. For more information about the limits of messageExpiry, see Amazon
                Web Services IoT Core message broker and protocol limits and quotas from the Amazon Web Services
                Reference Guide.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don’t use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. The following example userProperties
                parameter is a JSON string which represents two User Properties. Note that it needs to be
                base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/topics/{topic}"),
            path_params=[param[str]("topic", topic)],
            query_params=[
                param[int | None]("qos", qos),
                param[bool | None]("retain", retain),
                param[str | None]("contentType", content_type_query),
                param[str | None]("responseTopic", response_topic),
                param[int | None]("messageExpiry", message_expiry),
            ],
            headers=[
                param[str | None]("x-amz-mqtt5-user-properties", x_amz_mqtt5_user_properties),
                param[XAmzMqtt5PayloadFormatIndicatorOrStr | None](
                    "x-amz-mqtt5-payload-format-indicator", x_amz_mqtt5_payload_format_indicator
                ),
                param[str | None]("x-amz-mqtt5-correlation-data", x_amz_mqtt5_correlation_data),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=publish_error_mapper,
            request_options=request_options,
        )

    def rotate_tunnel_access_token(
        self,
        x_amz_target: XAmzTargetRotateTunnelAccessTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RotateTunnelAccessTokenErrorBody]:
        """Revokes the current client access token (CAT) and returns new CAT for clients to use when reconnecting to
        secure tunneling to access the same tunnel. Requires permission to access the RotateTunnelAccessToken action.
        Rotating the CAT doesn't extend the tunnel duration. For example, say the tunnel duration is 12 hours and the
        tunnel has already been open for 4 hours. When you rotate the access tokens, the new tokens that are generated
        can only be used for the remaining 8 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#RotateTunnelAccessToken"),
            headers=[
                param[XAmzTargetRotateTunnelAccessTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rotate_tunnel_access_token_error_mapper,
            request_options=request_options,
        )

    def send_direct_message(
        self,
        client_id: str,
        topic: str,
        *,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        confirmation: bool | None = None,
        timeout: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendDirectMessageResponse, SendDirectMessageErrorBody]:
        """Sends an MQTT message directly to a specific client identified by its client ID. SendDirectMessage targets a
        single client ID. The receiving client does not need to subscribe to the topic, but the receiver's policy must
        allow iot:Receive on the specified topic. Requires permission to access the SendDirectMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing.

        Args:
            client_id: The unique identifier of the MQTT client to send the message to. Client IDs must not exceed 128
                characters and can't start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded)
                when they contain characters that are not valid in HTTP requests, such as spaces, forward slashes (/),
                and UTF-8 characters. For more information, see Amazon Web Services IoT Core message broker and protocol
                limits and quotas.
            topic: The topic of the outbound MQTT Publish message to the receiving client. For more information, see
                Amazon Web Services IoT Core message broker and protocol limits and quotas.
            content_type_query: The MQTT5 content type property forwarded to the receiving client (for example,
                application/json).
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic describes the topic which the receiver should publish to as part of the request-response flow. The
                topic must not contain wildcard characters. For more information, see Amazon Web Services IoT Core
                message broker and protocol limits and quotas.
            confirmation: A Boolean value that specifies whether to wait for delivery confirmation from the receiving
                client. When set to true, the API delivers the message at QoS 1 and waits for the client to send a
                delivery confirmation (PUBACK) before returning a successful response. If delivery confirmation is not
                received within the specified timeout period, the API returns HTTP 504. When set to false, the API
                delivers the message at QoS 0 and returns after Amazon Web Services IoT Core attempts to deliver the
                message. Valid values: true | false Default value: false
            timeout: An integer that represents the maximum time, in seconds, to wait for a delivery confirmation
                (PUBACK) from the receiving client after the message has been delivered. This parameter is only used
                when confirmation is set to true. If confirmation is false, this parameter is ignored. The total API
                response time may be higher than this value due to internal processing. Set your HTTP client timeout to
                a value greater than this parameter. Valid range: 1 to 15 seconds. Default value: 5 seconds.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don't use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. For MQTT 3.1.1 clients, user properties are
                silently dropped. The following example userProperties parameter is a JSON string which represents two
                User Properties. Note that it needs to be base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/connections/{clientId}/messages"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[
                param[str]("topic", topic),
                param[str | None]("contentType", content_type_query),
                param[str | None]("responseTopic", response_topic),
                param[bool | None]("confirmation", confirmation),
                param[int | None]("timeout", timeout),
            ],
            headers=[
                param[str | None]("x-amz-mqtt5-user-properties", x_amz_mqtt5_user_properties),
                param[XAmzMqtt5PayloadFormatIndicatorOrStr | None](
                    "x-amz-mqtt5-payload-format-indicator", x_amz_mqtt5_payload_format_indicator
                ),
                param[str | None]("x-amz-mqtt5-correlation-data", x_amz_mqtt5_correlation_data),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendDirectMessageResponse],
            error_mapper=send_direct_message_error_mapper,
            request_options=request_options,
        )

    def set_v2_logging_level(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingLevelErrorBody]:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingLevel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingLevelRequest | V2LoggingLevelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=set_v2_logging_level_error_mapper,
            request_options=request_options,
        )

    def set_v2_logging_options(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingOptionsErrorBody]:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=set_v2_logging_options_error_mapper,
            request_options=request_options,
        )

    def start_bulk_associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartBulkAssociateWirelessDeviceWithMulticastGroupErrorBody]:
        """Starts a bulk association of all qualifying wireless devices with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/multicast-groups/{Id}/bulk"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_bulk_associate_wireless_device_with_multicast_group_error_mapper,
            request_options=request_options,
        )

    def start_bulk_disassociate_wireless_device_from_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartBulkDisassociateWirelessDeviceFromMulticastGroupErrorBody]:
        """Starts a bulk disassociatin of all qualifying wireless devices from a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/multicast-groups/{Id}/bulk"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_bulk_disassociate_wireless_device_from_multicast_group_error_mapper,
            request_options=request_options,
        )

    def start_single_wireless_device_import_task(
        self,
        *,
        body: WirelessSingleDeviceImportTaskRequest | WirelessSingleDeviceImportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSingleWirelessDeviceImportTaskResponse, StartSingleWirelessDeviceImportTaskErrorBody]:
        """Start import task for a single wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless_single_device_import_task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessSingleDeviceImportTaskRequest | WirelessSingleDeviceImportTaskRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartSingleWirelessDeviceImportTaskResponse],
            error_mapper=start_single_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    def stop_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopSuiteRunErrorBody]:
        """Stops a Device Advisor test suite run that is currently running. Requires permission to access the
        StopSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite run to be stopped.
            suite_run_id: Suite run ID of the test suite run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}/stop"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id), param[str]("suiteRunId", suite_run_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_suite_run_error_mapper,
            request_options=request_options,
        )

    def test_wireless_device(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TestWirelessDeviceResponse, TestWirelessDeviceErrorBody]:
        """Simulates a provisioned device by sending an uplink data payload of Hello.

        Args:
            id_: The ID of the wireless device to test.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-devices/{Id}/test"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TestWirelessDeviceResponse],
            error_mapper=test_wireless_device_error_mapper,
            request_options=request_options,
        )

    def update_encryption_configuration(
        self,
        *,
        body: EncryptionConfigurationRequest | EncryptionConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEncryptionConfigurationErrorBody]:
        """Updates the encryption configuration. By default, Amazon Web Services IoT Core encrypts your data at rest
        using Amazon Web Services owned keys. Amazon Web Services IoT Core also supports symmetric customer managed keys
        from Key Management Service (KMS). With customer managed keys, you create, own, and manage the KMS keys in your
        Amazon Web Services account. Before using this API, you must set up permissions for Amazon Web Services IoT Core
        to access KMS. For more information, see Data encryption at rest in the Amazon Web Services IoT Core Developer
        Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/encryption-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EncryptionConfigurationRequest | EncryptionConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    def update_event_configuration_by_resource_types(
        self,
        *,
        body: (
            GetEventConfigurationByResourceTypesResponse | GetEventConfigurationByResourceTypesResponseDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEventConfigurationByResourceTypesErrorBody]:
        """Update the event configuration based on resource types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/event-configurations-resource-types"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GetEventConfigurationByResourceTypesResponse | GetEventConfigurationByResourceTypesResponseDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_event_configuration_by_resource_types_error_mapper,
            request_options=request_options,
        )

    def update_metric_configuration(
        self,
        *,
        body: GetMetricConfigurationResponse | GetMetricConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMetricConfigurationErrorBody]:
        """Update the summary metric configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/metric-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMetricConfigurationResponse | GetMetricConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_metric_configuration_error_mapper,
            request_options=request_options,
        )

    def update_package_configuration(
        self,
        *,
        client_token: str | None = None,
        body: GetPackageConfigurationResponse | GetPackageConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePackageConfigurationErrorBody]:
        """Updates the software package configuration. Requires permission to access the UpdatePackageConfiguration and
        iam:PassRole actions.

        Args:
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/package-configuration"),
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPackageConfigurationResponse | GetPackageConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_package_configuration_error_mapper,
            request_options=request_options,
        )

    def update_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: PositionsRequest | PositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePositionErrorBody]:
        """Update the position information of a resource. This action is no longer supported. Calls to update the
        position information should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier of the resource for which position is updated.
            resource_type: Resource type of the resource for which position is updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PositionsRequest | PositionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_position_error_mapper,
            request_options=request_options,
        )

    def update_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourcePositionErrorBody]:
        """Update the position information of a given wireless device or a wireless gateway resource. The position
        coordinates are based on the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is updated. It can be the
                wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is updated, which can be a wireless
                device or a wireless gateway.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/resource-positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_resource_position_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_multicast_group_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMulticastGroupWithFuotaTask2ErrorBody]:
        """Associate a multicast group with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-group"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_multicast_group_with_fuota_task2_error_mapper,
            request_options=request_options,
        )

    async def associate_sbom_with_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        body: PackagesVersionsSbomRequest | PackagesVersionsSbomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateSbomWithPackageVersionResponse, AssociateSbomWithPackageVersionErrorBody]:
        """Associates the selected software bill of materials (SBOM) with a specific software package version. Requires
        permission to access the AssociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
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
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}/sbom"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesVersionsSbomRequest | PackagesVersionsSbomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateSbomWithPackageVersionResponse],
            error_mapper=associate_sbom_with_package_version_error_mapper,
            request_options=request_options,
        )

    async def associate_wireless_device_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithFuotaTaskErrorBody]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithMulticastGroupErrorBody]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/multicast-groups/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def close_tunnel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CloseTunnelErrorBody]:
        """Closes a tunnel identified by the unique tunnel id. When a CloseTunnel request is received, we close the
        WebSocket connections between the client and proxy server so no data can be transmitted. Requires permission to
        access the CloseTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#CloseTunnel"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=close_tunnel_error_mapper,
            request_options=request_options,
        )

    async def delete_connection(
        self,
        client_id: str,
        *,
        clean_session: bool | None = None,
        prevent_will_message: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectionErrorBody]:
        """Disconnects a connected MQTT client from Amazon Web Services IoT Core. When you disconnect a client, Amazon
        Web Services IoT Core closes the client's network connection and optionally cleans the session state. Requires
        permission to access the DeleteConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to disconnect. The client ID can't start with a dollar
                sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain characters that are
                not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8 characters.
            clean_session: Specifies whether to remove the client's persistent session state when disconnecting. Set to
                TRUE to delete all session information, including subscriptions and queued messages. Set to FALSE to
                preserve the session state for persistent sessions. For clean sessions this parameter will be ignored.
                By default, this is set to FALSE (preserves the session state).
            prevent_will_message: Controls if Amazon Web Services IoT Core publishes the client's Last Will and
                Testament (LWT) message upon disconnection. Set to TRUE to prevent publishing the LWT message. Set to
                FALSE to ensure that LWT is published. By default, this is set to FALSE (LWT message is published).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/connections/{clientId}"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[
                param[bool | None]("cleanSession", clean_session),
                param[bool | None]("preventWillMessage", prevent_will_message),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_v2_logging_level(
        self,
        target_type: TargetTypeVariantQipmwbOrStr,
        target_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteV2LoggingLevelErrorBody]:
        """Deletes a logging level. Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            target_name: The name of the resource for which you are configuring logging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr]("targetType", target_type),
                param[str]("targetName", target_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_v2_logging_level_error_mapper,
            request_options=request_options,
        )

    async def deregister_wireless_device(
        self,
        identifier: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeregisterWirelessDeviceErrorBody]:
        """Deregister a wireless device from AWS IoT Wireless.

        Args:
            identifier: The identifier of the wireless device to deregister from AWS IoT Wireless.
            wireless_device_type: The type of wireless device to deregister from AWS IoT Wireless, which can be LoRaWAN
                or Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless-devices/{Identifier}/deregister"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[WirelessDeviceTypeOrStr | None]("WirelessDeviceType", wireless_device_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=deregister_wireless_device_error_mapper,
            request_options=request_options,
        )

    async def describe_encryption_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEncryptionConfigurationResponse, DescribeEncryptionConfigurationErrorBody]:
        """Retrieves the encryption configuration for resources and data of your Amazon Web Services account in Amazon
        Web Services IoT Core. For more information, see Data encryption at rest in the Amazon Web Services IoT Core
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/encryption-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeEncryptionConfigurationResponse],
            error_mapper=describe_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_tunnel(
        self, x_amz_target: XAmzTargetDescribeTunnelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTunnelErrorBody]:
        """Gets information about a tunnel identified by the unique tunnel id. Requires permission to access the
        DescribeTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeTunnel"),
            headers=[
                param[XAmzTargetDescribeTunnelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_tunnel_error_mapper,
            request_options=request_options,
        )

    async def disassociate_sbom_from_package_version(
        self,
        package_name: str,
        version_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateSbomFromPackageVersionErrorBody]:
        """Disassociates the selected software bill of materials (SBOM) from a specific software package version.
        Requires permission to access the DisassociateSbomWithPackageVersion action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}/sbom"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_sbom_from_package_version_error_mapper,
            request_options=request_options,
        )

    async def get_connection(
        self,
        client_id: str,
        *,
        include_socket_information: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectionResponse, GetConnectionErrorBody]:
        """Retrieves connection information for the specified MQTT client. Requires permission to access the
        GetConnection action.

        Args:
            client_id: The unique identifier of the MQTT client to retrieve connection information. The client ID can't
                start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            include_socket_information: Specifies if socket information (sourcePort, targetPort, sourceIp, targetIp)
                should be included in the GetConnection response. Set to TRUE to include socket information. Set to
                FALSE to omit socket information. By default, this is set to FALSE. See the developer guide for how to
                authorize this parameter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/connections/{clientId}"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[param[bool | None]("includeSocketInformation", include_socket_information)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectionResponse],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    async def get_event_configuration_by_resource_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventConfigurationByResourceTypesResponse, GetEventConfigurationByResourceTypesErrorBody]:
        """Get the event configuration based on resource types.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/event-configurations-resource-types"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEventConfigurationByResourceTypesResponse],
            error_mapper=get_event_configuration_by_resource_types_error_mapper,
            request_options=request_options,
        )

    async def get_metric_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMetricConfigurationResponse, GetMetricConfigurationErrorBody]:
        """Get the metric configuration status for this AWS account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/metric-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMetricConfigurationResponse],
            error_mapper=get_metric_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_metrics(
        self,
        *,
        body: MetricsRequest | MetricsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetricsResponse, GetMetricsErrorBody]:
        """Get the summary metrics for this AWS account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/metrics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsRequest | MetricsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMetricsResponse],
            error_mapper=get_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_package_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPackageConfigurationResponse, GetPackageConfigurationErrorBody]:
        """Gets information about the specified software package's configuration. Requires permission to access the
        GetPackageConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/package-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPackageConfigurationResponse],
            error_mapper=get_package_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPositionResponse, GetPositionErrorBody]:
        """Get the position information for a given resource. This action is no longer supported. Calls to retrieve the
        position information should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to retrieve the position information.
            resource_type: Resource type of the resource for which position information is retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPositionResponse],
            error_mapper=get_position_error_mapper,
            request_options=request_options,
        )

    async def get_position_estimate(
        self,
        *,
        body: PositionEstimateRequest | PositionEstimateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPositionEstimateResponse, GetPositionEstimateErrorBody]:
        """Get estimated position information as a payload in GeoJSON format. The payload measurement data is resolved
        using solvers that are provided by third-party vendors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/position-estimate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PositionEstimateRequest | PositionEstimateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPositionEstimateResponse],
            error_mapper=get_position_estimate_error_mapper,
            request_options=request_options,
        )

    async def get_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourcePositionResponse, GetResourcePositionErrorBody]:
        """Get the position information for a given wireless device or a wireless gateway resource. The position
        information uses the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is retrieved. It can be
                the wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is retrieved, which can be a wireless
                device or a wireless gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/resource-positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourcePositionResponse],
            error_mapper=get_resource_position_error_mapper,
            request_options=request_options,
        )

    async def get_retained_message(
        self, topic: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRetainedMessageResponse, GetRetainedMessageErrorBody]:
        """Gets the details of a single retained message for the specified topic. This action returns the message
        payload of the retained message, which can incur messaging costs. To list only the topic names of the retained
        messages, call ListRetainedMessages. Requires permission to access the GetRetainedMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing - Messaging.

        Args:
            topic: The topic name of the retained message to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/retainedMessage/{topic}"),
            path_params=[param[str]("topic", topic)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRetainedMessageResponse],
            error_mapper=get_retained_message_error_mapper,
            request_options=request_options,
        )

    async def get_service_endpoint(
        self,
        *,
        service_type: ServiceTypeGetServiceEndpointOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetServiceEndpointResponse, GetServiceEndpointErrorBody]:
        """Gets the account-specific endpoint for Configuration and Update Server (CUPS) protocol or LoRaWAN Network
        Server (LNS) connections.

        Args:
            service_type: The service type for which to get endpoint information about. Can be CUPS for the
                Configuration and Update Server endpoint, or LNS for the LoRaWAN Network Server endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/service-endpoint"),
            query_params=[param[ServiceTypeGetServiceEndpointOrStr | None]("serviceType", service_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetServiceEndpointResponse],
            error_mapper=get_service_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_suite_run_report(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSuiteRunReportResponse, GetSuiteRunReportErrorBody]:
        """Gets a report download link for a successful Device Advisor qualifying test suite run. Requires permission to
        access the GetSuiteRunReport action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            suite_run_id: Suite run ID of the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}/report"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id), param[str]("suiteRunId", suite_run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSuiteRunReportResponse],
            error_mapper=get_suite_run_report_error_mapper,
            request_options=request_options,
        )

    async def get_thing_connectivity_data(
        self,
        thing_name: str,
        *,
        body: ThingsConnectivityDataRequest | ThingsConnectivityDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetThingConnectivityDataResponse, GetThingConnectivityDataErrorBody]:
        """Retrieves the live connectivity status per device. If a device has never connected to IoT Core or was
        disconnected for more than 1 hour before fleet indexing's thingConnectivityIndexingMode was enabled, the
        response will have the connected field set to false with no additional session details.

        Args:
            thing_name: The name of your IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/things/{thingName}/connectivity-data"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsConnectivityDataRequest | ThingsConnectivityDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetThingConnectivityDataResponse],
            error_mapper=get_thing_connectivity_data_error_mapper,
            request_options=request_options,
        )

    async def get_v2_logging_options(
        self, *, verbose: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetV2LoggingOptionsResponse, GetV2LoggingOptionsErrorBody]:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingOptions"),
            query_params=[param[bool | None]("verbose", verbose)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetV2LoggingOptionsResponse],
            error_mapper=get_v2_logging_options_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_device_statistics(
        self, wireless_device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessDeviceStatisticsResponse, GetWirelessDeviceStatisticsErrorBody]:
        """Gets operating information about a wireless device.

        Args:
            wireless_device_id: The ID of the wireless device for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices/{WirelessDeviceId}/statistics"),
            path_params=[param[str]("WirelessDeviceId", wireless_device_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessDeviceStatisticsResponse],
            error_mapper=get_wireless_device_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_gateway_firmware_information(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayFirmwareInformationResponse, GetWirelessGatewayFirmwareInformationErrorBody]:
        """Gets the firmware version and other information about a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Id}/firmware-information"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessGatewayFirmwareInformationResponse],
            error_mapper=get_wireless_gateway_firmware_information_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_gateway_statistics(
        self, wireless_gateway_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayStatisticsResponse, GetWirelessGatewayStatisticsErrorBody]:
        """Gets operating information about a wireless gateway.

        Args:
            wireless_gateway_id: The ID of the wireless gateway for which to get the data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{WirelessGatewayId}/statistics"),
            path_params=[param[str]("WirelessGatewayId", wireless_gateway_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessGatewayStatisticsResponse],
            error_mapper=get_wireless_gateway_statistics_error_mapper,
            request_options=request_options,
        )

    async def list_named_shadows_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNamedShadowsForThingResponse, ListNamedShadowsForThingErrorBody]:
        """Lists the shadows for the specified thing. Requires permission to access the ListNamedShadowsForThing action.

        Args:
            thing_name: The name of the thing.
            next_token: The token to retrieve the next set of results.
            page_size: The result page size.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/api/things/shadow/ListNamedShadowsForThing/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNamedShadowsForThingResponse],
            error_mapper=list_named_shadows_for_thing_error_mapper,
            request_options=request_options,
        )

    async def list_retained_messages(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRetainedMessagesResponse, ListRetainedMessagesErrorBody]:
        """Lists summary information about the retained messages stored for the account. This action returns only the
        topic names of the retained messages. It doesn't return any message payloads. Although this action doesn't
        return a message payload, it can still incur messaging costs. To get the message payload of a retained message,
        call GetRetainedMessage with the topic name of the retained message. Requires permission to access the
        ListRetainedMessages action. For more information about messaging costs, see Amazon Web Services IoT Core
        pricing - Messaging.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/retainedMessage"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRetainedMessagesResponse],
            error_mapper=list_retained_messages_error_mapper,
            request_options=request_options,
        )

    async def list_sbom_validation_results(
        self,
        package_name: str,
        version_name: str,
        *,
        validation_result: ValidationResultListSbomValidationResultsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSbomValidationResultsResponse, ListSbomValidationResultsErrorBody]:
        """The validation results for all software bill of materials (SBOM) attached to a specific software package
        version. Requires permission to access the ListSbomValidationResults action.

        Args:
            package_name: The name of the new software package.
            version_name: The name of the new package version.
            validation_result: The end result of the
            max_results: The maximum number of results to return at one time.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/packages/{packageName}/versions/{versionName}/sbom-validation-results"),
            path_params=[param[str]("packageName", package_name), param[str]("versionName", version_name)],
            query_params=[
                param[ValidationResultListSbomValidationResultsOrStr | None]("validationResult", validation_result),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSbomValidationResultsResponse],
            error_mapper=list_sbom_validation_results_error_mapper,
            request_options=request_options,
        )

    async def list_subscriptions(
        self,
        client_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionsResponse, ListSubscriptionsErrorBody]:
        """Returns a list of all subscriptions for MQTT clients with active sessions, including offline clients with
        persistent sessions. Requires permission to access the ListSubscriptions action.

        Args:
            client_id: The unique identifier of the MQTT client to list subscriptions for. The client ID can't start
                with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded) when they contain
                characters that are not valid in HTTP requests, such as spaces, forward slashes (/), and UTF-8
                characters.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of subscriptions to return in a single request. By default, this is set to
                20.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/connections/{clientId}/subscriptions"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubscriptionsResponse],
            error_mapper=list_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def list_thing_principals_v2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsV2Response, ListThingPrincipalsV2ErrorBody]:
        """Lists the principals associated with the specified thing. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all principals, including both the EXCLUSIVE_THING and
                NON_EXCLUSIVE_THING attachment types. EXCLUSIVE_THING - Attaches the specified principal to the
                specified thing, exclusively. The thing will be the only thing that’s attached to the principal.
                NON_EXCLUSIVE_THING - Attaches the specified principal to the specified thing. Multiple things can be
                attached to the principal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/principals-v2"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[ThingPrincipalTypeListThingPrincipalsV2OrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingPrincipalsV2Response],
            error_mapper=list_thing_principals_v2_error_mapper,
            request_options=request_options,
        )

    async def list_tunnels(
        self, x_amz_target: XAmzTargetListTunnelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """List all tunnels for an Amazon Web Services account. Tunnels are listed by creation time in descending order,
        newer tunnels will be listed before older tunnels. Requires permission to access the ListTunnels action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListTunnels"),
            headers=[
                param[XAmzTargetListTunnelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_v2_logging_levels(
        self,
        *,
        target_type: TargetTypeVariantQipmwbOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevelsErrorBody]:
        """Lists logging levels. Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be DEFAULT, THING_GROUP,
                CLIENT_ID, SOURCE_IP, or PRINCIPAL_ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[TargetTypeVariantQipmwbOrStr | None]("targetType", target_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListV2LoggingLevelsResponse],
            error_mapper=list_v2_logging_levels_error_mapper,
            request_options=request_options,
        )

    async def list_wireless_device_import_tasks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessDeviceImportTasksResponse, ListWirelessDeviceImportTasksErrorBody]:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_tasks"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWirelessDeviceImportTasksResponse],
            error_mapper=list_wireless_device_import_tasks_error_mapper,
            request_options=request_options,
        )

    async def open_tunnel(
        self, x_amz_target: XAmzTargetOpenTunnelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, OpenTunnelErrorBody]:
        """Creates a new tunnel, and returns two client access tokens for clients to use to connect to the IoT Secure
        Tunneling proxy server. Requires permission to access the OpenTunnel action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#OpenTunnel"),
            headers=[
                param[XAmzTargetOpenTunnelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=open_tunnel_error_mapper,
            request_options=request_options,
        )

    async def publish(
        self,
        topic: str,
        *,
        qos: int | None = None,
        retain: bool | None = None,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        message_expiry: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PublishErrorBody]:
        """Publishes an MQTT message. Requires permission to access the Publish action. For more information about MQTT
        messages, see MQTT Protocol in the IoT Developer Guide. For more information about messaging costs, see Amazon
        Web Services IoT Core pricing - Messaging.

        Args:
            topic: The name of the MQTT topic.
            qos: The Quality of Service (QoS) level. The default QoS level is 0.
            retain: A Boolean value that determines whether to set the RETAIN flag when the message is published.
                Setting the RETAIN flag causes the message to be retained and sent to new subscribers to the topic.
                Valid values: true | false Default value: false
            content_type_query: A UTF-8 encoded string that describes the content of the publishing message.
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic is used to describe the topic which the receiver should publish to as part of the request-response
                flow. The topic must not contain wildcard characters.
            message_expiry: A user-defined integer value that represents the message expiry interval in seconds. If
                absent, the message doesn't expire. For more information about the limits of messageExpiry, see Amazon
                Web Services IoT Core message broker and protocol limits and quotas from the Amazon Web Services
                Reference Guide.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don’t use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. The following example userProperties
                parameter is a JSON string which represents two User Properties. Note that it needs to be
                base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/topics/{topic}"),
            path_params=[param[str]("topic", topic)],
            query_params=[
                param[int | None]("qos", qos),
                param[bool | None]("retain", retain),
                param[str | None]("contentType", content_type_query),
                param[str | None]("responseTopic", response_topic),
                param[int | None]("messageExpiry", message_expiry),
            ],
            headers=[
                param[str | None]("x-amz-mqtt5-user-properties", x_amz_mqtt5_user_properties),
                param[XAmzMqtt5PayloadFormatIndicatorOrStr | None](
                    "x-amz-mqtt5-payload-format-indicator", x_amz_mqtt5_payload_format_indicator
                ),
                param[str | None]("x-amz-mqtt5-correlation-data", x_amz_mqtt5_correlation_data),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=publish_error_mapper,
            request_options=request_options,
        )

    async def rotate_tunnel_access_token(
        self,
        x_amz_target: XAmzTargetRotateTunnelAccessTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RotateTunnelAccessTokenErrorBody]:
        """Revokes the current client access token (CAT) and returns new CAT for clients to use when reconnecting to
        secure tunneling to access the same tunnel. Requires permission to access the RotateTunnelAccessToken action.
        Rotating the CAT doesn't extend the tunnel duration. For example, say the tunnel duration is 12 hours and the
        tunnel has already been open for 4 hours. When you rotate the access tokens, the new tokens that are generated
        can only be used for the remaining 8 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#RotateTunnelAccessToken"),
            headers=[
                param[XAmzTargetRotateTunnelAccessTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rotate_tunnel_access_token_error_mapper,
            request_options=request_options,
        )

    async def send_direct_message(
        self,
        client_id: str,
        topic: str,
        *,
        content_type_query: str | None = None,
        response_topic: str | None = None,
        confirmation: bool | None = None,
        timeout: int | None = None,
        x_amz_mqtt5_user_properties: str | None = None,
        x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None,
        x_amz_mqtt5_correlation_data: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendDirectMessageResponse, SendDirectMessageErrorBody]:
        """Sends an MQTT message directly to a specific client identified by its client ID. SendDirectMessage targets a
        single client ID. The receiving client does not need to subscribe to the topic, but the receiver's policy must
        allow iot:Receive on the specified topic. Requires permission to access the SendDirectMessage action. For more
        information about messaging costs, see Amazon Web Services IoT Core pricing.

        Args:
            client_id: The unique identifier of the MQTT client to send the message to. Client IDs must not exceed 128
                characters and can't start with a dollar sign ($). MQTT client IDs must be URL encoded (percent-encoded)
                when they contain characters that are not valid in HTTP requests, such as spaces, forward slashes (/),
                and UTF-8 characters. For more information, see Amazon Web Services IoT Core message broker and protocol
                limits and quotas.
            topic: The topic of the outbound MQTT Publish message to the receiving client. For more information, see
                Amazon Web Services IoT Core message broker and protocol limits and quotas.
            content_type_query: The MQTT5 content type property forwarded to the receiving client (for example,
                application/json).
            response_topic: A UTF-8 encoded string that's used as the topic name for a response message. The response
                topic describes the topic which the receiver should publish to as part of the request-response flow. The
                topic must not contain wildcard characters. For more information, see Amazon Web Services IoT Core
                message broker and protocol limits and quotas.
            confirmation: A Boolean value that specifies whether to wait for delivery confirmation from the receiving
                client. When set to true, the API delivers the message at QoS 1 and waits for the client to send a
                delivery confirmation (PUBACK) before returning a successful response. If delivery confirmation is not
                received within the specified timeout period, the API returns HTTP 504. When set to false, the API
                delivers the message at QoS 0 and returns after Amazon Web Services IoT Core attempts to deliver the
                message. Valid values: true | false Default value: false
            timeout: An integer that represents the maximum time, in seconds, to wait for a delivery confirmation
                (PUBACK) from the receiving client after the message has been delivered. This parameter is only used
                when confirmation is set to true. If confirmation is false, this parameter is ignored. The total API
                response time may be higher than this value due to internal processing. Set your HTTP client timeout to
                a value greater than this parameter. Valid range: 1 to 15 seconds. Default value: 5 seconds.
            x_amz_mqtt5_user_properties: A JSON string that contains an array of JSON objects. If you don't use Amazon
                Web Services SDK or CLI, you must encode the JSON string to base64 format before adding it to the HTTP
                header. userProperties is an HTTP header value in the API. For MQTT 3.1.1 clients, user properties are
                silently dropped. The following example userProperties parameter is a JSON string which represents two
                User Properties. Note that it needs to be base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]
            x_amz_mqtt5_payload_format_indicator: An Enum string value that indicates whether the payload is formatted
                as UTF-8. payloadFormatIndicator is an HTTP header value in the API.
            x_amz_mqtt5_correlation_data: The base64-encoded binary data used by the sender of the request message to
                identify which request the response message is for when it's received. correlationData is an HTTP header
                value in the API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/connections/{clientId}/messages"),
            path_params=[param[str]("clientId", client_id)],
            query_params=[
                param[str]("topic", topic),
                param[str | None]("contentType", content_type_query),
                param[str | None]("responseTopic", response_topic),
                param[bool | None]("confirmation", confirmation),
                param[int | None]("timeout", timeout),
            ],
            headers=[
                param[str | None]("x-amz-mqtt5-user-properties", x_amz_mqtt5_user_properties),
                param[XAmzMqtt5PayloadFormatIndicatorOrStr | None](
                    "x-amz-mqtt5-payload-format-indicator", x_amz_mqtt5_payload_format_indicator
                ),
                param[str | None]("x-amz-mqtt5-correlation-data", x_amz_mqtt5_correlation_data),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendDirectMessageResponse],
            error_mapper=send_direct_message_error_mapper,
            request_options=request_options,
        )

    async def set_v2_logging_level(
        self,
        *,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingLevelErrorBody]:
        """Sets the logging level. Requires permission to access the SetV2LoggingLevel action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingLevel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingLevelRequest | V2LoggingLevelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=set_v2_logging_level_error_mapper,
            request_options=request_options,
        )

    async def set_v2_logging_options(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingOptionsErrorBody]:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=set_v2_logging_options_error_mapper,
            request_options=request_options,
        )

    async def start_bulk_associate_wireless_device_with_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartBulkAssociateWirelessDeviceWithMulticastGroupErrorBody]:
        """Starts a bulk association of all qualifying wireless devices with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/multicast-groups/{Id}/bulk"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_bulk_associate_wireless_device_with_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def start_bulk_disassociate_wireless_device_from_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartBulkDisassociateWirelessDeviceFromMulticastGroupErrorBody]:
        """Starts a bulk disassociatin of all qualifying wireless devices from a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/multicast-groups/{Id}/bulk"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_bulk_disassociate_wireless_device_from_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def start_single_wireless_device_import_task(
        self,
        *,
        body: WirelessSingleDeviceImportTaskRequest | WirelessSingleDeviceImportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSingleWirelessDeviceImportTaskResponse, StartSingleWirelessDeviceImportTaskErrorBody]:
        """Start import task for a single wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless_single_device_import_task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessSingleDeviceImportTaskRequest | WirelessSingleDeviceImportTaskRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartSingleWirelessDeviceImportTaskResponse],
            error_mapper=start_single_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    async def stop_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopSuiteRunErrorBody]:
        """Stops a Device Advisor test suite run that is currently running. Requires permission to access the
        StopSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite run to be stopped.
            suite_run_id: Suite run ID of the test suite run to be stopped.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}/stop"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id), param[str]("suiteRunId", suite_run_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_suite_run_error_mapper,
            request_options=request_options,
        )

    async def test_wireless_device(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TestWirelessDeviceResponse, TestWirelessDeviceErrorBody]:
        """Simulates a provisioned device by sending an uplink data payload of Hello.

        Args:
            id_: The ID of the wireless device to test.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-devices/{Id}/test"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TestWirelessDeviceResponse],
            error_mapper=test_wireless_device_error_mapper,
            request_options=request_options,
        )

    async def update_encryption_configuration(
        self,
        *,
        body: EncryptionConfigurationRequest | EncryptionConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEncryptionConfigurationErrorBody]:
        """Updates the encryption configuration. By default, Amazon Web Services IoT Core encrypts your data at rest
        using Amazon Web Services owned keys. Amazon Web Services IoT Core also supports symmetric customer managed keys
        from Key Management Service (KMS). With customer managed keys, you create, own, and manage the KMS keys in your
        Amazon Web Services account. Before using this API, you must set up permissions for Amazon Web Services IoT Core
        to access KMS. For more information, see Data encryption at rest in the Amazon Web Services IoT Core Developer
        Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/encryption-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EncryptionConfigurationRequest | EncryptionConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_event_configuration_by_resource_types(
        self,
        *,
        body: (
            GetEventConfigurationByResourceTypesResponse | GetEventConfigurationByResourceTypesResponseDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEventConfigurationByResourceTypesErrorBody]:
        """Update the event configuration based on resource types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/event-configurations-resource-types"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GetEventConfigurationByResourceTypesResponse | GetEventConfigurationByResourceTypesResponseDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_event_configuration_by_resource_types_error_mapper,
            request_options=request_options,
        )

    async def update_metric_configuration(
        self,
        *,
        body: GetMetricConfigurationResponse | GetMetricConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMetricConfigurationErrorBody]:
        """Update the summary metric configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/metric-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMetricConfigurationResponse | GetMetricConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_metric_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_package_configuration(
        self,
        *,
        client_token: str | None = None,
        body: GetPackageConfigurationResponse | GetPackageConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePackageConfigurationErrorBody]:
        """Updates the software package configuration. Requires permission to access the UpdatePackageConfiguration and
        iam:PassRole actions.

        Args:
            client_token: A unique case-sensitive identifier that you can provide to ensure the idempotency of the
                request. Don't reuse this client token if a new idempotent request is required.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/package-configuration"),
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPackageConfigurationResponse | GetPackageConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_package_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: PositionsRequest | PositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePositionErrorBody]:
        """Update the position information of a resource. This action is no longer supported. Calls to update the
        position information should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier of the resource for which position is updated.
            resource_type: Resource type of the resource for which position is updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PositionsRequest | PositionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_position_error_mapper,
            request_options=request_options,
        )

    async def update_resource_position(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeAwsIoTOperationsApiOrStr,
        *,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourcePositionErrorBody]:
        """Update the position information of a given wireless device or a wireless gateway resource. The position
        coordinates are based on the World Geodetic System (WGS84).

        Args:
            resource_identifier: The identifier of the resource for which position information is updated. It can be the
                wireless device ID or the wireless gateway ID, depending on the resource type.
            resource_type: The type of resource for which position information is updated, which can be a wireless
                device or a wireless gateway.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/resource-positions/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeAwsIoTOperationsApiOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_resource_position_error_mapper,
            request_options=request_options,
        )
