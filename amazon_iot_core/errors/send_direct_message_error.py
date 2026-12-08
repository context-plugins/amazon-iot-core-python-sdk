from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.forbidden_exception import ForbiddenException
from ..models.gateway_timeout_exception import GatewayTimeoutException
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.request_entity_too_large_exception import RequestEntityTooLargeException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException

SendDirectMessageErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | ForbiddenException
    | ResourceNotFoundException
    | RequestEntityTooLargeException
    | ThrottlingException
    | InternalFailureException
    | GatewayTimeoutException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SendDirectMessageError:
    def map(self, status_code: int, content: bytes) -> SendDirectMessageErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 403:
                return decode_json[ForbiddenException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 413:
                return decode_json[RequestEntityTooLargeException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 504:
                return decode_json[GatewayTimeoutException](content)
            case _:
                return RawError(status_code, content)


send_direct_message_error_mapper: Final[ErrorMapper[SendDirectMessageErrorBody]] = _SendDirectMessageError()
