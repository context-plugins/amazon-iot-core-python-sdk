from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_request_exception import InvalidRequestException
from ..models.invalid_state_transition_exception import InvalidStateTransitionException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException

CancelJobExecutionErrorBody: TypeAlias = (
    InvalidRequestException
    | ResourceNotFoundException
    | InvalidStateTransitionException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CancelJobExecutionError:
    def map(self, status_code: int, content: bytes) -> CancelJobExecutionErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[InvalidStateTransitionException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


cancel_job_execution_error_mapper: Final[ErrorMapper[CancelJobExecutionErrorBody]] = _CancelJobExecutionError()
