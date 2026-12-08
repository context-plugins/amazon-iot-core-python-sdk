from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.method_not_allowed_exception import MethodNotAllowedException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException

ListRetainedMessagesErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | MethodNotAllowedException
    | ThrottlingException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListRetainedMessagesError:
    def map(self, status_code: int, content: bytes) -> ListRetainedMessagesErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 405:
                return decode_json[MethodNotAllowedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


list_retained_messages_error_mapper: Final[ErrorMapper[ListRetainedMessagesErrorBody]] = _ListRetainedMessagesError()
