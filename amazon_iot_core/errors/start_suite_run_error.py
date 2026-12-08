from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_iotdeviceadvisor_conflict_exception import ApiIotdeviceadvisorConflictException
from ..models.api_iotdeviceadvisor_internal_server_exception import ApiIotdeviceadvisorInternalServerException

StartSuiteRunErrorBody: TypeAlias = (
    ApiIotdeviceadvisorConflictException | ApiIotdeviceadvisorInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _StartSuiteRunError:
    def map(self, status_code: int, content: bytes) -> StartSuiteRunErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiIotdeviceadvisorConflictException](content)
            case 500:
                return decode_json[ApiIotdeviceadvisorInternalServerException](content)
            case _:
                return RawError(status_code, content)


start_suite_run_error_mapper: Final[ErrorMapper[StartSuiteRunErrorBody]] = _StartSuiteRunError()
