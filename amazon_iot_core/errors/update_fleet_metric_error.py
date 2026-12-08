from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.index_not_ready_exception import IndexNotReadyException
from ..models.internal_failure_exception import InternalFailureException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException
from ..models.version_conflict_exception import VersionConflictException

UpdateFleetMetricErrorBody: TypeAlias = (
    IndexNotReadyException
    | UnauthorizedException
    | ResourceNotFoundException
    | VersionConflictException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateFleetMetricError:
    def map(self, status_code: int, content: bytes) -> UpdateFleetMetricErrorBody:
        match status_code:
            case 400:
                return decode_json[IndexNotReadyException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[VersionConflictException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


update_fleet_metric_error_mapper: Final[ErrorMapper[UpdateFleetMetricErrorBody]] = _UpdateFleetMetricError()
