from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException

UpdateEventConfigurationsErrorBody: TypeAlias = InvalidRequestException | InternalFailureException | RawError


@dataclass(frozen=True, slots=True)
class _UpdateEventConfigurationsError:
    def map(self, status_code: int, content: bytes) -> UpdateEventConfigurationsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


update_event_configurations_error_mapper: Final[
    ErrorMapper[UpdateEventConfigurationsErrorBody]
] = _UpdateEventConfigurationsError()
