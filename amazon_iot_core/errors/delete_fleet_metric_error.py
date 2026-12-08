from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException
from ..models.version_conflict_exception import VersionConflictException

DeleteFleetMetricErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | VersionConflictException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteFleetMetricError:
    def map(self, status_code: int, content: bytes) -> DeleteFleetMetricErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 409:
                return decode_json[VersionConflictException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


delete_fleet_metric_error_mapper: Final[ErrorMapper[DeleteFleetMetricErrorBody]] = _DeleteFleetMetricError()
