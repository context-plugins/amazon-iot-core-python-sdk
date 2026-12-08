from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_exception import InternalException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException

ListTopicRuleDestinationsErrorBody: TypeAlias = (
    InvalidRequestException | UnauthorizedException | InternalException | ServiceUnavailableException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListTopicRuleDestinationsError:
    def map(self, status_code: int, content: bytes) -> ListTopicRuleDestinationsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 500:
                return decode_json[InternalException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


list_topic_rule_destinations_error_mapper: Final[
    ErrorMapper[ListTopicRuleDestinationsErrorBody]
] = _ListTopicRuleDestinationsError()
