from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_already_exists_exception import ResourceAlreadyExistsException

CreateDimensionErrorBody: TypeAlias = (
    InvalidRequestException
    | ResourceAlreadyExistsException
    | LimitExceededException
    | InternalFailureException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateDimensionError:
    def map(self, status_code: int, content: bytes) -> CreateDimensionErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 409:
                return decode_json[ResourceAlreadyExistsException](content)
            case 410:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


create_dimension_error_mapper: Final[ErrorMapper[CreateDimensionErrorBody]] = _CreateDimensionError()
