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
from ..errors.create_topic_rule_error import CreateTopicRuleErrorBody, create_topic_rule_error_mapper
from ..errors.delete_topic_rule_error import DeleteTopicRuleErrorBody, delete_topic_rule_error_mapper
from ..errors.disable_topic_rule_error import DisableTopicRuleErrorBody, disable_topic_rule_error_mapper
from ..errors.enable_topic_rule_error import EnableTopicRuleErrorBody, enable_topic_rule_error_mapper
from ..errors.get_topic_rule_error import GetTopicRuleErrorBody, get_topic_rule_error_mapper
from ..errors.list_topic_rules_error import ListTopicRulesErrorBody, list_topic_rules_error_mapper
from ..errors.replace_topic_rule_error import ReplaceTopicRuleErrorBody, replace_topic_rule_error_mapper
from ..models.get_topic_rule_response import GetTopicRuleResponse
from ..models.list_topic_rules_response import ListTopicRulesResponse
from ..models.topic_rule_payload import TopicRulePayload, TopicRulePayloadDict
from ..server.server import Server


class Rules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RulesWithRawResponse(client, server, auth)

    def create_topic_rule(
        self,
        rule_name: str,
        *,
        x_amz_tagging: str | None = None,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Creates a rule. Creating rules is an administrator-level action. Any user who has permission to create rules
        will be able to access data processed by the rule. Requires permission to access the CreateTopicRule action.

        Args:
            rule_name: The name of the rule.
            x_amz_tagging: Metadata which can be used to manage the topic rule. For URI Request parameters use format:
                ...key1=value1&key2=value2... For the CLI command-line parameter use format: --tags
                "key1=value1&key2=value2..." For the cli-input-json file use format: "tags":
                "key1=value1&key2=value2..."
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; ResourceAlreadyExistsException InternalException
                InvalidRequestException; SqlParseException ServiceUnavailableException UnauthorizedException ``error``
                is ``InvalidRequestException | UnauthorizedException | ConflictingResourceUpdateException |
                InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_topic_rule(
                rule_name, x_amz_tagging=x_amz_tagging, body=body, request_options=request_options
            ),
        )

    def delete_topic_rule(self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the rule. Requires permission to access the DeleteTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_topic_rule(rule_name, request_options=request_options))

    def disable_topic_rule(self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Disables the rule. Requires permission to access the DisableTopicRule action.

        Args:
            rule_name: The name of the rule to disable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.disable_topic_rule(rule_name, request_options=request_options))

    def enable_topic_rule(self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Enables the rule. Requires permission to access the EnableTopicRule action.

        Args:
            rule_name: The name of the topic rule to enable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.enable_topic_rule(rule_name, request_options=request_options))

    def get_topic_rule(
        self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTopicRuleResponse:
        """Gets information about the rule. Requires permission to access the GetTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_topic_rule(rule_name, request_options=request_options))

    def list_topic_rules(
        self,
        *,
        topic: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_disabled: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTopicRulesResponse:
        """Lists the rules for the specific topic. Requires permission to access the ListTopicRules action.

        Args:
            topic: The topic.
            max_results: The maximum number of results to return.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            rule_disabled: Specifies whether the rule is disabled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_topic_rules(
                topic=topic,
                max_results=max_results,
                next_token=next_token,
                rule_disabled=rule_disabled,
                request_options=request_options,
            ),
        )

    def replace_topic_rule(
        self,
        rule_name: str,
        *,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Replaces the rule. You must specify all parameters for the new rule. Creating rules is an administrator-level
        action. Any user who has permission to create rules will be able to access data processed by the rule. Requires
        permission to access the ReplaceTopicRule action.

        Args:
            rule_name: The name of the rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException; SqlParseException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.replace_topic_rule(rule_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RulesWithRawResponse:
        return self._with_raw_response


class AsyncRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRulesWithRawResponse(client, server, auth)

    async def create_topic_rule(
        self,
        rule_name: str,
        *,
        x_amz_tagging: str | None = None,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Creates a rule. Creating rules is an administrator-level action. Any user who has permission to create rules
        will be able to access data processed by the rule. Requires permission to access the CreateTopicRule action.

        Args:
            rule_name: The name of the rule.
            x_amz_tagging: Metadata which can be used to manage the topic rule. For URI Request parameters use format:
                ...key1=value1&key2=value2... For the CLI command-line parameter use format: --tags
                "key1=value1&key2=value2..." For the cli-input-json file use format: "tags":
                "key1=value1&key2=value2..."
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; ResourceAlreadyExistsException InternalException
                InvalidRequestException; SqlParseException ServiceUnavailableException UnauthorizedException ``error``
                is ``InvalidRequestException | UnauthorizedException | ConflictingResourceUpdateException |
                InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_topic_rule(
                rule_name, x_amz_tagging=x_amz_tagging, body=body, request_options=request_options
            ),
        )

    async def delete_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the rule. Requires permission to access the DeleteTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_topic_rule(rule_name, request_options=request_options))

    async def disable_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Disables the rule. Requires permission to access the DisableTopicRule action.

        Args:
            rule_name: The name of the rule to disable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.disable_topic_rule(rule_name, request_options=request_options))

    async def enable_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Enables the rule. Requires permission to access the EnableTopicRule action.

        Args:
            rule_name: The name of the topic rule to enable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.enable_topic_rule(rule_name, request_options=request_options))

    async def get_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTopicRuleResponse:
        """Gets information about the rule. Requires permission to access the GetTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_topic_rule(rule_name, request_options=request_options))

    async def list_topic_rules(
        self,
        *,
        topic: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_disabled: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTopicRulesResponse:
        """Lists the rules for the specific topic. Requires permission to access the ListTopicRules action.

        Args:
            topic: The topic.
            max_results: The maximum number of results to return.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            rule_disabled: Specifies whether the rule is disabled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_topic_rules(
                topic=topic,
                max_results=max_results,
                next_token=next_token,
                rule_disabled=rule_disabled,
                request_options=request_options,
            ),
        )

    async def replace_topic_rule(
        self,
        rule_name: str,
        *,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Replaces the rule. You must specify all parameters for the new rule. Creating rules is an administrator-level
        action. Any user who has permission to create rules will be able to access data processed by the rule. Requires
        permission to access the ReplaceTopicRule action.

        Args:
            rule_name: The name of the rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException; SqlParseException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.replace_topic_rule(rule_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRulesWithRawResponse:
        return self._with_raw_response


class RulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_topic_rule(
        self,
        rule_name: str,
        *,
        x_amz_tagging: str | None = None,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateTopicRuleErrorBody]:
        """Creates a rule. Creating rules is an administrator-level action. Any user who has permission to create rules
        will be able to access data processed by the rule. Requires permission to access the CreateTopicRule action.

        Args:
            rule_name: The name of the rule.
            x_amz_tagging: Metadata which can be used to manage the topic rule. For URI Request parameters use format:
                ...key1=value1&key2=value2... For the CLI command-line parameter use format: --tags
                "key1=value1&key2=value2..." For the cli-input-json file use format: "tags":
                "key1=value1&key2=value2..."
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[str | None]("x-amz-tagging", x_amz_tagging), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TopicRulePayload | TopicRulePayloadDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=create_topic_rule_error_mapper,
            request_options=request_options,
        )

    def delete_topic_rule(
        self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteTopicRuleErrorBody]:
        """Deletes the rule. Requires permission to access the DeleteTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_topic_rule_error_mapper,
            request_options=request_options,
        )

    def disable_topic_rule(
        self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisableTopicRuleErrorBody]:
        """Disables the rule. Requires permission to access the DisableTopicRule action.

        Args:
            rule_name: The name of the rule to disable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{ruleName}/disable"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=disable_topic_rule_error_mapper,
            request_options=request_options,
        )

    def enable_topic_rule(
        self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, EnableTopicRuleErrorBody]:
        """Enables the rule. Requires permission to access the EnableTopicRule action.

        Args:
            rule_name: The name of the topic rule to enable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{ruleName}/enable"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=enable_topic_rule_error_mapper,
            request_options=request_options,
        )

    def get_topic_rule(
        self, rule_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTopicRuleResponse, GetTopicRuleErrorBody]:
        """Gets information about the rule. Requires permission to access the GetTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTopicRuleResponse],
            error_mapper=get_topic_rule_error_mapper,
            request_options=request_options,
        )

    def list_topic_rules(
        self,
        *,
        topic: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_disabled: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTopicRulesResponse, ListTopicRulesErrorBody]:
        """Lists the rules for the specific topic. Requires permission to access the ListTopicRules action.

        Args:
            topic: The topic.
            max_results: The maximum number of results to return.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            rule_disabled: Specifies whether the rule is disabled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules"),
            query_params=[
                param[str | None]("topic", topic),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("ruleDisabled", rule_disabled),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTopicRulesResponse],
            error_mapper=list_topic_rules_error_mapper,
            request_options=request_options,
        )

    def replace_topic_rule(
        self,
        rule_name: str,
        *,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ReplaceTopicRuleErrorBody]:
        """Replaces the rule. You must specify all parameters for the new rule. Creating rules is an administrator-level
        action. Any user who has permission to create rules will be able to access data processed by the rule. Requires
        permission to access the ReplaceTopicRule action.

        Args:
            rule_name: The name of the rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TopicRulePayload | TopicRulePayloadDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=replace_topic_rule_error_mapper,
            request_options=request_options,
        )


class AsyncRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_topic_rule(
        self,
        rule_name: str,
        *,
        x_amz_tagging: str | None = None,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateTopicRuleErrorBody]:
        """Creates a rule. Creating rules is an administrator-level action. Any user who has permission to create rules
        will be able to access data processed by the rule. Requires permission to access the CreateTopicRule action.

        Args:
            rule_name: The name of the rule.
            x_amz_tagging: Metadata which can be used to manage the topic rule. For URI Request parameters use format:
                ...key1=value1&key2=value2... For the CLI command-line parameter use format: --tags
                "key1=value1&key2=value2..." For the cli-input-json file use format: "tags":
                "key1=value1&key2=value2..."
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[str | None]("x-amz-tagging", x_amz_tagging), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TopicRulePayload | TopicRulePayloadDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=create_topic_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteTopicRuleErrorBody]:
        """Deletes the rule. Requires permission to access the DeleteTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_topic_rule_error_mapper,
            request_options=request_options,
        )

    async def disable_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisableTopicRuleErrorBody]:
        """Disables the rule. Requires permission to access the DisableTopicRule action.

        Args:
            rule_name: The name of the rule to disable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{ruleName}/disable"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=disable_topic_rule_error_mapper,
            request_options=request_options,
        )

    async def enable_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, EnableTopicRuleErrorBody]:
        """Enables the rule. Requires permission to access the EnableTopicRule action.

        Args:
            rule_name: The name of the topic rule to enable.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{ruleName}/enable"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=enable_topic_rule_error_mapper,
            request_options=request_options,
        )

    async def get_topic_rule(
        self, rule_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTopicRuleResponse, GetTopicRuleErrorBody]:
        """Gets information about the rule. Requires permission to access the GetTopicRule action.

        Args:
            rule_name: The name of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTopicRuleResponse],
            error_mapper=get_topic_rule_error_mapper,
            request_options=request_options,
        )

    async def list_topic_rules(
        self,
        *,
        topic: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_disabled: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTopicRulesResponse, ListTopicRulesErrorBody]:
        """Lists the rules for the specific topic. Requires permission to access the ListTopicRules action.

        Args:
            topic: The topic.
            max_results: The maximum number of results to return.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            rule_disabled: Specifies whether the rule is disabled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules"),
            query_params=[
                param[str | None]("topic", topic),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("ruleDisabled", rule_disabled),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTopicRulesResponse],
            error_mapper=list_topic_rules_error_mapper,
            request_options=request_options,
        )

    async def replace_topic_rule(
        self,
        rule_name: str,
        *,
        body: TopicRulePayload | TopicRulePayloadDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ReplaceTopicRuleErrorBody]:
        """Replaces the rule. You must specify all parameters for the new rule. Creating rules is an administrator-level
        action. Any user who has permission to create rules will be able to access data processed by the rule. Requires
        permission to access the ReplaceTopicRule action.

        Args:
            rule_name: The name of the rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/rules/{ruleName}"),
            path_params=[param[str]("ruleName", rule_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TopicRulePayload | TopicRulePayloadDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=replace_topic_rule_error_mapper,
            request_options=request_options,
        )
