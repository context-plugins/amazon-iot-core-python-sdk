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
from ..errors.associate_wireless_device_with_thing_error import (
    AssociateWirelessDeviceWithThingErrorBody,
    associate_wireless_device_with_thing_error_mapper,
)
from ..errors.associate_wireless_gateway_with_thing_error import (
    AssociateWirelessGatewayWithThingErrorBody,
    associate_wireless_gateway_with_thing_error_mapper,
)
from ..errors.attach_thing_principal2_error import AttachThingPrincipal2ErrorBody, attach_thing_principal2_error_mapper
from ..errors.cancel_job_execution_error import CancelJobExecutionErrorBody, cancel_job_execution_error_mapper
from ..errors.create_thing_error import CreateThingErrorBody, create_thing_error_mapper
from ..errors.delete_job_execution_error import DeleteJobExecutionErrorBody, delete_job_execution_error_mapper
from ..errors.delete_thing_error import DeleteThingErrorBody, delete_thing_error_mapper
from ..errors.describe_job_execution2_error import DescribeJobExecution2ErrorBody, describe_job_execution2_error_mapper
from ..errors.describe_thing_error import DescribeThingErrorBody, describe_thing_error_mapper
from ..errors.detach_thing_principal2_error import DetachThingPrincipal2ErrorBody, detach_thing_principal2_error_mapper
from ..errors.disassociate_wireless_device_from_thing_error import (
    DisassociateWirelessDeviceFromThingErrorBody,
    disassociate_wireless_device_from_thing_error_mapper,
)
from ..errors.disassociate_wireless_gateway_from_thing_error import (
    DisassociateWirelessGatewayFromThingErrorBody,
    disassociate_wireless_gateway_from_thing_error_mapper,
)
from ..errors.list_job_executions_for_job2_error import (
    ListJobExecutionsForJob2ErrorBody,
    list_job_executions_for_job2_error_mapper,
)
from ..errors.list_job_executions_for_thing2_error import (
    ListJobExecutionsForThing2ErrorBody,
    list_job_executions_for_thing2_error_mapper,
)
from ..errors.list_thing_groups_for_thing2_error import (
    ListThingGroupsForThing2ErrorBody,
    list_thing_groups_for_thing2_error_mapper,
)
from ..errors.list_thing_principals2_error import ListThingPrincipals2ErrorBody, list_thing_principals2_error_mapper
from ..errors.list_things_error import ListThingsErrorBody, list_things_error_mapper
from ..errors.list_things_in_billing_group2_error import (
    ListThingsInBillingGroup2ErrorBody,
    list_things_in_billing_group2_error_mapper,
)
from ..errors.list_things_in_thing_group2_error import (
    ListThingsInThingGroup2ErrorBody,
    list_things_in_thing_group2_error_mapper,
)
from ..errors.register_thing_error import RegisterThingErrorBody, register_thing_error_mapper
from ..errors.update_thing_error import UpdateThingErrorBody, update_thing_error_mapper
from ..models.create_thing_response import CreateThingResponse
from ..models.describe_job_execution_response import DescribeJobExecutionResponse
from ..models.describe_thing_response import DescribeThingResponse
from ..models.enums.status_variant_keydvk import StatusVariantKeydvkOrStr
from ..models.enums.thing_principal_type_list_thing_principals_v2 import ThingPrincipalTypeListThingPrincipalsV2OrStr
from ..models.list_job_executions_for_job_response import ListJobExecutionsForJobResponse
from ..models.list_job_executions_for_thing_response import ListJobExecutionsForThingResponse
from ..models.list_thing_groups_for_thing_response import ListThingGroupsForThingResponse
from ..models.list_thing_principals_response import ListThingPrincipalsResponse
from ..models.list_things_in_billing_group_response import ListThingsInBillingGroupResponse
from ..models.list_things_in_thing_group_response import ListThingsInThingGroupResponse
from ..models.list_things_response import ListThingsResponse
from ..models.register_thing_response import RegisterThingResponse
from ..models.things_jobs_cancel_request import ThingsJobsCancelRequest, ThingsJobsCancelRequestDict
from ..models.things_request import ThingsRequest, ThingsRequestDict
from ..models.things_request_register_thing import ThingsRequestRegisterThing, ThingsRequestRegisterThingDict
from ..models.things_request_update_thing import ThingsRequestUpdateThing, ThingsRequestUpdateThingDict
from ..models.wireless_devices_thing_request import WirelessDevicesThingRequest, WirelessDevicesThingRequestDict
from ..models.wireless_gateways_thing_request import WirelessGatewaysThingRequest, WirelessGatewaysThingRequestDict
from ..server.server import Server


class Things:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThingsWithRawResponse(client, server, auth)

    def associate_wireless_device_with_thing(
        self,
        id_: str,
        *,
        body: WirelessDevicesThingRequest | WirelessDevicesThingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless device with a thing.

        Args:
            id_: The ID of the resource to update.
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
            self._with_raw_response.associate_wireless_device_with_thing(
                id_, body=body, request_options=request_options
            ),
        )

    def associate_wireless_gateway_with_thing(
        self,
        id_: str,
        *,
        body: WirelessGatewaysThingRequest | WirelessGatewaysThingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless gateway with a thing.

        Args:
            id_: The ID of the resource to update.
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
            self._with_raw_response.associate_wireless_gateway_with_thing(
                id_, body=body, request_options=request_options
            ),
        )

    def attach_thing_principal2(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities. Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
            thing_principal_type: The type of the relation you want to specify when you attach a principal to a thing.
                EXCLUSIVE_THING - Attaches the specified principal to the specified thing, exclusively. The thing will
                be the only thing that’s attached to the principal. NON_EXCLUSIVE_THING - Attaches the specified
                principal to the specified thing. Multiple things can be attached to the principal.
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
            self._with_raw_response.attach_thing_principal2(
                thing_name, x_amzn_principal, thing_principal_type=thing_principal_type, request_options=request_options
            ),
        )

    def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        force: bool | None = None,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Cancels the execution of a job for a given thing. Requires permission to access the CancelJobExecution
        action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            force: (Optional) If true the job execution will be canceled if it has status IN_PROGRESS or QUEUED,
                otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to cancel a
                job execution that is IN_PROGRESS, and you do not set force to true, then an
                InvalidStateTransitionException will be thrown. The default is false. Canceling a job execution which is
                "IN_PROGRESS", will cause the device to be unable to update the job execution status. Use caution and
                ensure that the device is able to recover to a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException InvalidStateTransitionException;
                VersionConflictException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InvalidStateTransitionException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_job_execution(
                job_id, thing_name, force=force, body=body, request_options=request_options
            ),
        )

    def create_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequest | ThingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateThingResponse:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown. This is a control plane operation. See Authorization for information
        about authorizing control plane actions. Requires permission to access the CreateThing action.

        Args:
            thing_name: The name of the thing to create. You can't change a thing's name after you create it. To change
                a thing's name, you must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_thing(thing_name, body=body, request_options=request_options))

    def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a job execution. Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: The ID of the job execution to be deleted. The executionNumber refers to the execution of
                a particular job on a particular device. Note that once a job execution is deleted, the executionNumber
                may be reused by IoT, so be sure you get and use the correct value here.
            force: (Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can only
                delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED" or
                "CANCELED") or an exception will occur. The default is false. Deleting a job execution which is
                "IN_PROGRESS", will cause the device to be unable to access job information or update the job execution
                status. Use caution and ensure that the device is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException InvalidStateTransitionException
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | InvalidStateTransitionException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_job_execution(
                job_id,
                thing_name,
                execution_number,
                force=force,
                namespace_id=namespace_id,
                request_options=request_options,
            ),
        )

    def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist. Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the DeleteThing request is
                rejected with a VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException VersionConflictException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | VersionConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_thing(
                thing_name, expected_version=expected_version, request_options=request_options
            ),
        )

    def describe_job_execution2(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeJobExecutionResponse:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_job_execution2(
                job_id, thing_name, execution_number=execution_number, request_options=request_options
            ),
        )

    def describe_thing(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeThingResponse:
        """Gets information about the specified thing. Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_thing(thing_name, request_options=request_options))

    def detach_thing_principal2(
        self, thing_name: str, x_amzn_principal: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. This call is asynchronous. It might take
        several seconds for the detachment to propagate. Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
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
            self._with_raw_response.detach_thing_principal2(
                thing_name, x_amzn_principal, request_options=request_options
            ),
        )

    def disassociate_wireless_device_from_thing(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless device from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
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
            self._with_raw_response.disassociate_wireless_device_from_thing(id_, request_options=request_options)
        )

    def disassociate_wireless_gateway_from_thing(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless gateway from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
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
            self._with_raw_response.disassociate_wireless_gateway_from_thing(id_, request_options=request_options)
        )

    def list_job_executions_for_job2(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForJobResponse:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_job_executions_for_job2(
                job_id, status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_job_executions_for_thing2(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForThingResponse:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_job_executions_for_thing2(
                thing_name,
                status=status,
                namespace_id=namespace_id,
                max_results=max_results,
                next_token=next_token,
                job_id=job_id,
                request_options=request_options,
            ),
        )

    def list_thing_groups_for_thing2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingGroupsForThingResponse:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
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
            self._with_raw_response.list_thing_groups_for_thing2(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_thing_principals2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingPrincipalsResponse:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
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
            self._with_raw_response.list_thing_principals2(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingsResponse:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide. Requires permission to access the ListThings action. You will not be charged
        for calling this API if an Access denied error is returned. You will also not be charged if no attributes or
        pagination token was provided in request and no pagination token and no results were returned.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: When true, the action returns the thing resources with attribute values that
                start with the attributeValue provided. When false, or not present, the action returns only the thing
                resources with attribute values that match the entire attributeValue provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_things(
                next_token=next_token,
                max_results=max_results,
                attribute_name=attribute_name,
                attribute_value=attribute_value,
                thing_type_name=thing_type_name,
                use_prefix_attribute_value=use_prefix_attribute_value,
                request_options=request_options,
            ),
        )

    def list_things_in_billing_group2(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingsInBillingGroupResponse:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_things_in_billing_group2(
                billing_group_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_things_in_thing_group2(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingsInThingGroupResponse:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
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
            self._with_raw_response.list_things_in_thing_group2(
                thing_group_name,
                recursive=recursive,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def register_thing(
        self,
        *,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterThingResponse:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary. Requires permission to access the
        RegisterThing action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalFailureException InvalidRequestException;
                ResourceRegistrationFailureException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ConflictingResourceUpdateException | InternalFailureException | ServiceUnavailableException |
                RawError``."""
        return unwrap(self._with_raw_response.register_thing(body=body, request_options=request_options))

    def update_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the data for a thing. Requires permission to access the UpdateThing action.

        Args:
            thing_name: The name of the thing to update. You can't change a thing's name. To change a thing's name, you
                must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException VersionConflictException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | VersionConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.update_thing(thing_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ThingsWithRawResponse:
        return self._with_raw_response


class AsyncThings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThingsWithRawResponse(client, server, auth)

    async def associate_wireless_device_with_thing(
        self,
        id_: str,
        *,
        body: WirelessDevicesThingRequest | WirelessDevicesThingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless device with a thing.

        Args:
            id_: The ID of the resource to update.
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
            await self._with_raw_response.associate_wireless_device_with_thing(
                id_, body=body, request_options=request_options
            ),
        )

    async def associate_wireless_gateway_with_thing(
        self,
        id_: str,
        *,
        body: WirelessGatewaysThingRequest | WirelessGatewaysThingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless gateway with a thing.

        Args:
            id_: The ID of the resource to update.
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
            await self._with_raw_response.associate_wireless_gateway_with_thing(
                id_, body=body, request_options=request_options
            ),
        )

    async def attach_thing_principal2(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities. Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
            thing_principal_type: The type of the relation you want to specify when you attach a principal to a thing.
                EXCLUSIVE_THING - Attaches the specified principal to the specified thing, exclusively. The thing will
                be the only thing that’s attached to the principal. NON_EXCLUSIVE_THING - Attaches the specified
                principal to the specified thing. Multiple things can be attached to the principal.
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
            await self._with_raw_response.attach_thing_principal2(
                thing_name, x_amzn_principal, thing_principal_type=thing_principal_type, request_options=request_options
            ),
        )

    async def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        force: bool | None = None,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Cancels the execution of a job for a given thing. Requires permission to access the CancelJobExecution
        action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            force: (Optional) If true the job execution will be canceled if it has status IN_PROGRESS or QUEUED,
                otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to cancel a
                job execution that is IN_PROGRESS, and you do not set force to true, then an
                InvalidStateTransitionException will be thrown. The default is false. Canceling a job execution which is
                "IN_PROGRESS", will cause the device to be unable to update the job execution status. Use caution and
                ensure that the device is able to recover to a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException InvalidStateTransitionException;
                VersionConflictException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InvalidStateTransitionException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_job_execution(
                job_id, thing_name, force=force, body=body, request_options=request_options
            ),
        )

    async def create_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequest | ThingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateThingResponse:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown. This is a control plane operation. See Authorization for information
        about authorizing control plane actions. Requires permission to access the CreateThing action.

        Args:
            thing_name: The name of the thing to create. You can't change a thing's name after you create it. To change
                a thing's name, you must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_thing(thing_name, body=body, request_options=request_options)
        )

    async def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a job execution. Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: The ID of the job execution to be deleted. The executionNumber refers to the execution of
                a particular job on a particular device. Note that once a job execution is deleted, the executionNumber
                may be reused by IoT, so be sure you get and use the correct value here.
            force: (Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can only
                delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED" or
                "CANCELED") or an exception will occur. The default is false. Deleting a job execution which is
                "IN_PROGRESS", will cause the device to be unable to access job information or update the job execution
                status. Use caution and ensure that the device is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException InvalidStateTransitionException
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | InvalidStateTransitionException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_job_execution(
                job_id,
                thing_name,
                execution_number,
                force=force,
                namespace_id=namespace_id,
                request_options=request_options,
            ),
        )

    async def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist. Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the DeleteThing request is
                rejected with a VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException VersionConflictException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | VersionConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_thing(
                thing_name, expected_version=expected_version, request_options=request_options
            ),
        )

    async def describe_job_execution2(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeJobExecutionResponse:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_job_execution2(
                job_id, thing_name, execution_number=execution_number, request_options=request_options
            ),
        )

    async def describe_thing(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeThingResponse:
        """Gets information about the specified thing. Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.describe_thing(thing_name, request_options=request_options))

    async def detach_thing_principal2(
        self, thing_name: str, x_amzn_principal: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. This call is asynchronous. It might take
        several seconds for the detachment to propagate. Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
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
            await self._with_raw_response.detach_thing_principal2(
                thing_name, x_amzn_principal, request_options=request_options
            ),
        )

    async def disassociate_wireless_device_from_thing(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless device from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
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
            await self._with_raw_response.disassociate_wireless_device_from_thing(id_, request_options=request_options)
        )

    async def disassociate_wireless_gateway_from_thing(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless gateway from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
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
            await self._with_raw_response.disassociate_wireless_gateway_from_thing(id_, request_options=request_options)
        )

    async def list_job_executions_for_job2(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForJobResponse:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_executions_for_job2(
                job_id, status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_job_executions_for_thing2(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForThingResponse:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_executions_for_thing2(
                thing_name,
                status=status,
                namespace_id=namespace_id,
                max_results=max_results,
                next_token=next_token,
                job_id=job_id,
                request_options=request_options,
            ),
        )

    async def list_thing_groups_for_thing2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingGroupsForThingResponse:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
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
            await self._with_raw_response.list_thing_groups_for_thing2(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_thing_principals2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingPrincipalsResponse:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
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
            await self._with_raw_response.list_thing_principals2(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingsResponse:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide. Requires permission to access the ListThings action. You will not be charged
        for calling this API if an Access denied error is returned. You will also not be charged if no attributes or
        pagination token was provided in request and no pagination token and no results were returned.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: When true, the action returns the thing resources with attribute values that
                start with the attributeValue provided. When false, or not present, the action returns only the thing
                resources with attribute values that match the entire attributeValue provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_things(
                next_token=next_token,
                max_results=max_results,
                attribute_name=attribute_name,
                attribute_value=attribute_value,
                thing_type_name=thing_type_name,
                use_prefix_attribute_value=use_prefix_attribute_value,
                request_options=request_options,
            ),
        )

    async def list_things_in_billing_group2(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingsInBillingGroupResponse:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_things_in_billing_group2(
                billing_group_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_things_in_thing_group2(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingsInThingGroupResponse:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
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
            await self._with_raw_response.list_things_in_thing_group2(
                thing_group_name,
                recursive=recursive,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def register_thing(
        self,
        *,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterThingResponse:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary. Requires permission to access the
        RegisterThing action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalFailureException InvalidRequestException;
                ResourceRegistrationFailureException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ConflictingResourceUpdateException | InternalFailureException | ServiceUnavailableException |
                RawError``."""
        return unwrap(await self._with_raw_response.register_thing(body=body, request_options=request_options))

    async def update_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the data for a thing. Requires permission to access the UpdateThing action.

        Args:
            thing_name: The name of the thing to update. You can't change a thing's name. To change a thing's name, you
                must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException VersionConflictException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | VersionConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_thing(thing_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncThingsWithRawResponse:
        return self._with_raw_response


class ThingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_wireless_device_with_thing(
        self,
        id_: str,
        *,
        body: WirelessDevicesThingRequest | WirelessDevicesThingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithThingErrorBody]:
        """Associates a wireless device with a thing.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/wireless-devices/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDevicesThingRequest | WirelessDevicesThingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_thing_error_mapper,
            request_options=request_options,
        )

    def associate_wireless_gateway_with_thing(
        self,
        id_: str,
        *,
        body: WirelessGatewaysThingRequest | WirelessGatewaysThingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessGatewayWithThingErrorBody]:
        """Associates a wireless gateway with a thing.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/wireless-gateways/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysThingRequest | WirelessGatewaysThingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_gateway_with_thing_error_mapper,
            request_options=request_options,
        )

    def attach_thing_principal2(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachThingPrincipal2ErrorBody]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities. Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
            thing_principal_type: The type of the relation you want to specify when you attach a principal to a thing.
                EXCLUSIVE_THING - Attaches the specified principal to the specified thing, exclusively. The thing will
                be the only thing that’s attached to the principal. NON_EXCLUSIVE_THING - Attaches the specified
                principal to the specified thing. Multiple things can be attached to the principal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[ThingPrincipalTypeListThingPrincipalsV2OrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            headers=[param[str]("x-amzn-principal", x_amzn_principal), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=attach_thing_principal2_error_mapper,
            request_options=request_options,
        )

    def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        force: bool | None = None,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CancelJobExecutionErrorBody]:
        """Cancels the execution of a job for a given thing. Requires permission to access the CancelJobExecution
        action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            force: (Optional) If true the job execution will be canceled if it has status IN_PROGRESS or QUEUED,
                otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to cancel a
                job execution that is IN_PROGRESS, and you do not set force to true, then an
                InvalidStateTransitionException will be thrown. The default is false. Canceling a job execution which is
                "IN_PROGRESS", will cause the device to be unable to update the job execution status. Use caution and
                ensure that the device is able to recover to a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsJobsCancelRequest | ThingsJobsCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=cancel_job_execution_error_mapper,
            request_options=request_options,
        )

    def create_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequest | ThingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingResponse, CreateThingErrorBody]:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown. This is a control plane operation. See Authorization for information
        about authorizing control plane actions. Requires permission to access the CreateThing action.

        Args:
            thing_name: The name of the thing to create. You can't change a thing's name after you create it. To change
                a thing's name, you must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsRequest | ThingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateThingResponse],
            error_mapper=create_thing_error_mapper,
            request_options=request_options,
        )

    def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteJobExecutionErrorBody]:
        """Deletes a job execution. Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: The ID of the job execution to be deleted. The executionNumber refers to the execution of
                a particular job on a particular device. Note that once a job execution is deleted, the executionNumber
                may be reused by IoT, so be sure you get and use the correct value here.
            force: (Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can only
                delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED" or
                "CANCELED") or an exception will occur. The default is false. Deleting a job execution which is
                "IN_PROGRESS", will cause the device to be unable to access job information or update the job execution
                status. Use caution and ensure that the device is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/executionNumber/{executionNumber}"),
            path_params=[
                param[str]("jobId", job_id),
                param[str]("thingName", thing_name),
                param[int]("executionNumber", execution_number),
            ],
            query_params=[param[bool | None]("force", force), param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_job_execution_error_mapper,
            request_options=request_options,
        )

    def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteThingErrorBody]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist. Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the DeleteThing request is
                rejected with a VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_thing_error_mapper,
            request_options=request_options,
        )

    def describe_job_execution2(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobExecutionResponse, DescribeJobExecution2ErrorBody]:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[int | None]("executionNumber", execution_number)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobExecutionResponse],
            error_mapper=describe_job_execution2_error_mapper,
            request_options=request_options,
        )

    def describe_thing(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingResponse, DescribeThingErrorBody]:
        """Gets information about the specified thing. Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeThingResponse],
            error_mapper=describe_thing_error_mapper,
            request_options=request_options,
        )

    def detach_thing_principal2(
        self, thing_name: str, x_amzn_principal: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DetachThingPrincipal2ErrorBody]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. This call is asynchronous. It might take
        several seconds for the detachment to propagate. Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[str]("x-amzn-principal", x_amzn_principal), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=detach_thing_principal2_error_mapper,
            request_options=request_options,
        )

    def disassociate_wireless_device_from_thing(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessDeviceFromThingErrorBody]:
        """Disassociates a wireless device from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-devices/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_device_from_thing_error_mapper,
            request_options=request_options,
        )

    def disassociate_wireless_gateway_from_thing(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessGatewayFromThingErrorBody]:
        """Disassociates a wireless gateway from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_gateway_from_thing_error_mapper,
            request_options=request_options,
        )

    def list_job_executions_for_job2(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJob2ErrorBody]:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/things"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobExecutionsForJobResponse],
            error_mapper=list_job_executions_for_job2_error_mapper,
            request_options=request_options,
        )

    def list_job_executions_for_thing2(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThing2ErrorBody]:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[str | None]("namespaceId", namespace_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("jobId", job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobExecutionsForThingResponse],
            error_mapper=list_job_executions_for_thing2_error_mapper,
            request_options=request_options,
        )

    def list_thing_groups_for_thing2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThing2ErrorBody]:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/thing-groups"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingGroupsForThingResponse],
            error_mapper=list_thing_groups_for_thing2_error_mapper,
            request_options=request_options,
        )

    def list_thing_principals2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsResponse, ListThingPrincipals2ErrorBody]:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingPrincipalsResponse],
            error_mapper=list_thing_principals2_error_mapper,
            request_options=request_options,
        )

    def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsResponse, ListThingsErrorBody]:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide. Requires permission to access the ListThings action. You will not be charged
        for calling this API if an Access denied error is returned. You will also not be charged if no attributes or
        pagination token was provided in request and no pagination token and no results were returned.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: When true, the action returns the thing resources with attribute values that
                start with the attributeValue provided. When false, or not present, the action returns only the thing
                resources with attribute values that match the entire attributeValue provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("attributeName", attribute_name),
                param[str | None]("attributeValue", attribute_value),
                param[str | None]("thingTypeName", thing_type_name),
                param[bool | None]("usePrefixAttributeValue", use_prefix_attribute_value),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingsResponse],
            error_mapper=list_things_error_mapper,
            request_options=request_options,
        )

    def list_things_in_billing_group2(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInBillingGroupResponse, ListThingsInBillingGroup2ErrorBody]:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups/{billingGroupName}/things"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingsInBillingGroupResponse],
            error_mapper=list_things_in_billing_group2_error_mapper,
            request_options=request_options,
        )

    def list_things_in_thing_group2(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInThingGroupResponse, ListThingsInThingGroup2ErrorBody]:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups/{thingGroupName}/things"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingsInThingGroupResponse],
            error_mapper=list_things_in_thing_group2_error_mapper,
            request_options=request_options,
        )

    def register_thing(
        self,
        *,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterThingResponse, RegisterThingErrorBody]:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary. Requires permission to access the
        RegisterThing action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/things"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsRequestRegisterThing | ThingsRequestRegisterThingDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterThingResponse],
            error_mapper=register_thing_error_mapper,
            request_options=request_options,
        )

    def update_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingErrorBody]:
        """Updates the data for a thing. Requires permission to access the UpdateThing action.

        Args:
            thing_name: The name of the thing to update. You can't change a thing's name. To change a thing's name, you
                must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsRequestUpdateThing | ThingsRequestUpdateThingDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_thing_error_mapper,
            request_options=request_options,
        )


class AsyncThingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_wireless_device_with_thing(
        self,
        id_: str,
        *,
        body: WirelessDevicesThingRequest | WirelessDevicesThingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithThingErrorBody]:
        """Associates a wireless device with a thing.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/wireless-devices/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDevicesThingRequest | WirelessDevicesThingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_thing_error_mapper,
            request_options=request_options,
        )

    async def associate_wireless_gateway_with_thing(
        self,
        id_: str,
        *,
        body: WirelessGatewaysThingRequest | WirelessGatewaysThingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessGatewayWithThingErrorBody]:
        """Associates a wireless gateway with a thing.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/wireless-gateways/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysThingRequest | WirelessGatewaysThingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_gateway_with_thing_error_mapper,
            request_options=request_options,
        )

    async def attach_thing_principal2(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachThingPrincipal2ErrorBody]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities. Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
            thing_principal_type: The type of the relation you want to specify when you attach a principal to a thing.
                EXCLUSIVE_THING - Attaches the specified principal to the specified thing, exclusively. The thing will
                be the only thing that’s attached to the principal. NON_EXCLUSIVE_THING - Attaches the specified
                principal to the specified thing. Multiple things can be attached to the principal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[ThingPrincipalTypeListThingPrincipalsV2OrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            headers=[param[str]("x-amzn-principal", x_amzn_principal), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=attach_thing_principal2_error_mapper,
            request_options=request_options,
        )

    async def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        force: bool | None = None,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CancelJobExecutionErrorBody]:
        """Cancels the execution of a job for a given thing. Requires permission to access the CancelJobExecution
        action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            force: (Optional) If true the job execution will be canceled if it has status IN_PROGRESS or QUEUED,
                otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to cancel a
                job execution that is IN_PROGRESS, and you do not set force to true, then an
                InvalidStateTransitionException will be thrown. The default is false. Canceling a job execution which is
                "IN_PROGRESS", will cause the device to be unable to update the job execution status. Use caution and
                ensure that the device is able to recover to a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsJobsCancelRequest | ThingsJobsCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=cancel_job_execution_error_mapper,
            request_options=request_options,
        )

    async def create_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequest | ThingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingResponse, CreateThingErrorBody]:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown. This is a control plane operation. See Authorization for information
        about authorizing control plane actions. Requires permission to access the CreateThing action.

        Args:
            thing_name: The name of the thing to create. You can't change a thing's name after you create it. To change
                a thing's name, you must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsRequest | ThingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateThingResponse],
            error_mapper=create_thing_error_mapper,
            request_options=request_options,
        )

    async def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteJobExecutionErrorBody]:
        """Deletes a job execution. Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: The ID of the job execution to be deleted. The executionNumber refers to the execution of
                a particular job on a particular device. Note that once a job execution is deleted, the executionNumber
                may be reused by IoT, so be sure you get and use the correct value here.
            force: (Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can only
                delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED" or
                "CANCELED") or an exception will occur. The default is false. Deleting a job execution which is
                "IN_PROGRESS", will cause the device to be unable to access job information or update the job execution
                status. Use caution and ensure that the device is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/executionNumber/{executionNumber}"),
            path_params=[
                param[str]("jobId", job_id),
                param[str]("thingName", thing_name),
                param[int]("executionNumber", execution_number),
            ],
            query_params=[param[bool | None]("force", force), param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_job_execution_error_mapper,
            request_options=request_options,
        )

    async def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteThingErrorBody]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist. Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the DeleteThing request is
                rejected with a VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_thing_error_mapper,
            request_options=request_options,
        )

    async def describe_job_execution2(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobExecutionResponse, DescribeJobExecution2ErrorBody]:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[int | None]("executionNumber", execution_number)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobExecutionResponse],
            error_mapper=describe_job_execution2_error_mapper,
            request_options=request_options,
        )

    async def describe_thing(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingResponse, DescribeThingErrorBody]:
        """Gets information about the specified thing. Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeThingResponse],
            error_mapper=describe_thing_error_mapper,
            request_options=request_options,
        )

    async def detach_thing_principal2(
        self, thing_name: str, x_amzn_principal: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DetachThingPrincipal2ErrorBody]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. This call is asynchronous. It might take
        several seconds for the detachment to propagate. Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[str]("x-amzn-principal", x_amzn_principal), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=detach_thing_principal2_error_mapper,
            request_options=request_options,
        )

    async def disassociate_wireless_device_from_thing(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessDeviceFromThingErrorBody]:
        """Disassociates a wireless device from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-devices/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_device_from_thing_error_mapper,
            request_options=request_options,
        )

    async def disassociate_wireless_gateway_from_thing(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessGatewayFromThingErrorBody]:
        """Disassociates a wireless gateway from its currently associated thing.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}/thing"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_gateway_from_thing_error_mapper,
            request_options=request_options,
        )

    async def list_job_executions_for_job2(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJob2ErrorBody]:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/things"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobExecutionsForJobResponse],
            error_mapper=list_job_executions_for_job2_error_mapper,
            request_options=request_options,
        )

    async def list_job_executions_for_thing2(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThing2ErrorBody]:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[str | None]("namespaceId", namespace_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("jobId", job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobExecutionsForThingResponse],
            error_mapper=list_job_executions_for_thing2_error_mapper,
            request_options=request_options,
        )

    async def list_thing_groups_for_thing2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThing2ErrorBody]:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/thing-groups"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingGroupsForThingResponse],
            error_mapper=list_thing_groups_for_thing2_error_mapper,
            request_options=request_options,
        )

    async def list_thing_principals2(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsResponse, ListThingPrincipals2ErrorBody]:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingPrincipalsResponse],
            error_mapper=list_thing_principals2_error_mapper,
            request_options=request_options,
        )

    async def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsResponse, ListThingsErrorBody]:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide. Requires permission to access the ListThings action. You will not be charged
        for calling this API if an Access denied error is returned. You will also not be charged if no attributes or
        pagination token was provided in request and no pagination token and no results were returned.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: When true, the action returns the thing resources with attribute values that
                start with the attributeValue provided. When false, or not present, the action returns only the thing
                resources with attribute values that match the entire attributeValue provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("attributeName", attribute_name),
                param[str | None]("attributeValue", attribute_value),
                param[str | None]("thingTypeName", thing_type_name),
                param[bool | None]("usePrefixAttributeValue", use_prefix_attribute_value),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingsResponse],
            error_mapper=list_things_error_mapper,
            request_options=request_options,
        )

    async def list_things_in_billing_group2(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInBillingGroupResponse, ListThingsInBillingGroup2ErrorBody]:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups/{billingGroupName}/things"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingsInBillingGroupResponse],
            error_mapper=list_things_in_billing_group2_error_mapper,
            request_options=request_options,
        )

    async def list_things_in_thing_group2(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInThingGroupResponse, ListThingsInThingGroup2ErrorBody]:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups/{thingGroupName}/things"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingsInThingGroupResponse],
            error_mapper=list_things_in_thing_group2_error_mapper,
            request_options=request_options,
        )

    async def register_thing(
        self,
        *,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterThingResponse, RegisterThingErrorBody]:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary. Requires permission to access the
        RegisterThing action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/things"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsRequestRegisterThing | ThingsRequestRegisterThingDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterThingResponse],
            error_mapper=register_thing_error_mapper,
            request_options=request_options,
        )

    async def update_thing(
        self,
        thing_name: str,
        *,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingErrorBody]:
        """Updates the data for a thing. Requires permission to access the UpdateThing action.

        Args:
            thing_name: The name of the thing to update. You can't change a thing's name. To change a thing's name, you
                must create a new thing, give it the new name, and then delete the old thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsRequestUpdateThing | ThingsRequestUpdateThingDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_thing_error_mapper,
            request_options=request_options,
        )
