from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_iotdeviceadvisor_internal_server_exception import ApiIotdeviceadvisorInternalServerException
from ..models.api_iotdeviceadvisor_validation_exception import ApiIotdeviceadvisorValidationException

ListSuiteRunsErrorBody: TypeAlias = (
    ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListSuiteRunsError:
    def map(self, status_code: int, content: bytes) -> ListSuiteRunsErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiIotdeviceadvisorValidationException](content)
            case 500:
                return decode_json[ApiIotdeviceadvisorInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_suite_runs_error_mapper: Final[ErrorMapper[ListSuiteRunsErrorBody]] = _ListSuiteRunsError()
