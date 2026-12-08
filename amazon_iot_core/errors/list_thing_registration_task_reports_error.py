from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.unauthorized_exception import UnauthorizedException

ListThingRegistrationTaskReportsErrorBody: TypeAlias = (
    InvalidRequestException | UnauthorizedException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListThingRegistrationTaskReportsError:
    def map(self, status_code: int, content: bytes) -> ListThingRegistrationTaskReportsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


list_thing_registration_task_reports_error_mapper: Final[
    ErrorMapper[ListThingRegistrationTaskReportsErrorBody]
] = _ListThingRegistrationTaskReportsError()
