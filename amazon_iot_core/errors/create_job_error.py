from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_request_exception import InvalidRequestException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_already_exists_exception import ResourceAlreadyExistsException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException

CreateJobErrorBody: TypeAlias = (
    InvalidRequestException
    | ResourceNotFoundException
    | ResourceAlreadyExistsException
    | LimitExceededException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateJobError:
    def map(self, status_code: int, content: bytes) -> CreateJobErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ResourceAlreadyExistsException](content)
            case 410:
                return decode_json[LimitExceededException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


create_job_error_mapper: Final[ErrorMapper[CreateJobErrorBody]] = _CreateJobError()
