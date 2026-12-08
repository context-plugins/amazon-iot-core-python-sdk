from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.forbidden_exception import ForbiddenException
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

GetConnectionErrorBody: TypeAlias = (
    InvalidRequestException
    | ForbiddenException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalFailureException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetConnectionError:
    def map(self, status_code: int, content: bytes) -> GetConnectionErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 403:
                return decode_json[ForbiddenException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


get_connection_error_mapper: Final[ErrorMapper[GetConnectionErrorBody]] = _GetConnectionError()
