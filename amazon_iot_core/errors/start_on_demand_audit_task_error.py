from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.limit_exceeded_exception import LimitExceededException

StartOnDemandAuditTaskErrorBody: TypeAlias = (
    InvalidRequestException | LimitExceededException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _StartOnDemandAuditTaskError:
    def map(self, status_code: int, content: bytes) -> StartOnDemandAuditTaskErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 410:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


start_on_demand_audit_task_error_mapper: Final[
    ErrorMapper[StartOnDemandAuditTaskErrorBody]
] = _StartOnDemandAuditTaskError()
