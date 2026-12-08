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
    json_decoder,
    param,
    unwrap,
)
from ..errors.attach_thing_principal_error import AttachThingPrincipalErrorBody, attach_thing_principal_error_mapper
from ..errors.detach_thing_principal_error import DetachThingPrincipalErrorBody, detach_thing_principal_error_mapper
from ..errors.list_principal_things_error import ListPrincipalThingsErrorBody, list_principal_things_error_mapper
from ..errors.list_principal_things_v2_error import (
    ListPrincipalThingsV2ErrorBody,
    list_principal_things_v2_error_mapper,
)
from ..errors.list_thing_principals_error import ListThingPrincipalsErrorBody, list_thing_principals_error_mapper
from ..models.enums.thing_principal_type_variant_dzwner import ThingPrincipalTypeVariantDzwnerOrStr
from ..models.list_principal_things_response import ListPrincipalThingsResponse
from ..models.list_principal_things_v2_response import ListPrincipalThingsV2Response
from ..models.list_thing_principals_response import ListThingPrincipalsResponse
from ..server.server import Server


class Principals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PrincipalsWithRawResponse(client, server, auth)

    def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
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
            self._with_raw_response.attach_thing_principal(
                thing_name, x_amzn_principal, thing_principal_type=thing_principal_type, request_options=request_options
            ),
        )

    def detach_thing_principal(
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
            self._with_raw_response.detach_thing_principal(
                thing_name, x_amzn_principal, request_options=request_options
            ),
        )

    def list_principal_things(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPrincipalThingsResponse:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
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
            self._with_raw_response.list_principal_things(
                x_amzn_principal, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_principal_things_v2(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPrincipalThingsV2Response:
        """Lists the things associated with the specified principal. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal. A principal can be an X.509 certificate or an Amazon Cognito ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all things, including both the EXCLUSIVE_THING and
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
            self._with_raw_response.list_principal_things_v2(
                x_amzn_principal,
                next_token=next_token,
                max_results=max_results,
                thing_principal_type=thing_principal_type,
                request_options=request_options,
            ),
        )

    def list_thing_principals(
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
            self._with_raw_response.list_thing_principals(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PrincipalsWithRawResponse:
        return self._with_raw_response


class AsyncPrincipals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPrincipalsWithRawResponse(client, server, auth)

    async def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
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
            await self._with_raw_response.attach_thing_principal(
                thing_name, x_amzn_principal, thing_principal_type=thing_principal_type, request_options=request_options
            ),
        )

    async def detach_thing_principal(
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
            await self._with_raw_response.detach_thing_principal(
                thing_name, x_amzn_principal, request_options=request_options
            ),
        )

    async def list_principal_things(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPrincipalThingsResponse:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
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
            await self._with_raw_response.list_principal_things(
                x_amzn_principal, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_principal_things_v2(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPrincipalThingsV2Response:
        """Lists the things associated with the specified principal. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal. A principal can be an X.509 certificate or an Amazon Cognito ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all things, including both the EXCLUSIVE_THING and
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
            await self._with_raw_response.list_principal_things_v2(
                x_amzn_principal,
                next_token=next_token,
                max_results=max_results,
                thing_principal_type=thing_principal_type,
                request_options=request_options,
            ),
        )

    async def list_thing_principals(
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
            await self._with_raw_response.list_thing_principals(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPrincipalsWithRawResponse:
        return self._with_raw_response


class PrincipalsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachThingPrincipalErrorBody]:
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
                param[ThingPrincipalTypeVariantDzwnerOrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            headers=[param[str]("x-amzn-principal", x_amzn_principal), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=attach_thing_principal_error_mapper,
            request_options=request_options,
        )

    def detach_thing_principal(
        self, thing_name: str, x_amzn_principal: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DetachThingPrincipalErrorBody]:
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
            error_mapper=detach_thing_principal_error_mapper,
            request_options=request_options,
        )

    def list_principal_things(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrincipalThingsResponse, ListPrincipalThingsErrorBody]:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/principals/things"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[str]("x-amzn-principal", x_amzn_principal)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPrincipalThingsResponse],
            error_mapper=list_principal_things_error_mapper,
            request_options=request_options,
        )

    def list_principal_things_v2(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrincipalThingsV2Response, ListPrincipalThingsV2ErrorBody]:
        """Lists the things associated with the specified principal. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal. A principal can be an X.509 certificate or an Amazon Cognito ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all things, including both the EXCLUSIVE_THING and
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
            url_template=self._server.default("/principals/things-v2"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[ThingPrincipalTypeVariantDzwnerOrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            headers=[param[str]("x-amzn-principal", x_amzn_principal)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPrincipalThingsV2Response],
            error_mapper=list_principal_things_v2_error_mapper,
            request_options=request_options,
        )

    def list_thing_principals(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsResponse, ListThingPrincipalsErrorBody]:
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
            error_mapper=list_thing_principals_error_mapper,
            request_options=request_options,
        )


class AsyncPrincipalsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachThingPrincipalErrorBody]:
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
                param[ThingPrincipalTypeVariantDzwnerOrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            headers=[param[str]("x-amzn-principal", x_amzn_principal), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=attach_thing_principal_error_mapper,
            request_options=request_options,
        )

    async def detach_thing_principal(
        self, thing_name: str, x_amzn_principal: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DetachThingPrincipalErrorBody]:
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
            error_mapper=detach_thing_principal_error_mapper,
            request_options=request_options,
        )

    async def list_principal_things(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrincipalThingsResponse, ListPrincipalThingsErrorBody]:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities. Requires permission to access the
        ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/principals/things"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[str]("x-amzn-principal", x_amzn_principal)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPrincipalThingsResponse],
            error_mapper=list_principal_things_error_mapper,
            request_options=request_options,
        )

    async def list_principal_things_v2(
        self,
        x_amzn_principal: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrincipalThingsV2Response, ListPrincipalThingsV2ErrorBody]:
        """Lists the things associated with the specified principal. A principal can be an X.509 certificate or an
        Amazon Cognito ID. Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal. A principal can be an X.509 certificate or an Amazon Cognito ID.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            thing_principal_type: The type of the relation you want to filter in the response. If no value is provided
                in this field, the response will list all things, including both the EXCLUSIVE_THING and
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
            url_template=self._server.default("/principals/things-v2"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[ThingPrincipalTypeVariantDzwnerOrStr | None]("thingPrincipalType", thing_principal_type),
            ],
            headers=[param[str]("x-amzn-principal", x_amzn_principal)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPrincipalThingsV2Response],
            error_mapper=list_principal_things_v2_error_mapper,
            request_options=request_options,
        )

    async def list_thing_principals(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsResponse, ListThingPrincipalsErrorBody]:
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
            error_mapper=list_thing_principals_error_mapper,
            request_options=request_options,
        )
