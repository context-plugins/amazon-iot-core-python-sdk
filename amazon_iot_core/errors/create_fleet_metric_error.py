from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.index_not_ready_exception import IndexNotReadyException
from ..models.internal_failure_exception import InternalFailureException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_already_exists_exception import ResourceAlreadyExistsException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException

CreateFleetMetricErrorBody: TypeAlias = (
    IndexNotReadyException
    | UnauthorizedException
    | ResourceNotFoundException
    | ResourceAlreadyExistsException
    | LimitExceededException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateFleetMetricError:
    def map(self, status_code: int, content: bytes) -> CreateFleetMetricErrorBody:
        match status_code:
            case 400:
                return decode_json[IndexNotReadyException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ResourceAlreadyExistsException](content)
            case 410:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


create_fleet_metric_error_mapper: Final[ErrorMapper[CreateFleetMetricErrorBody]] = _CreateFleetMetricError()
