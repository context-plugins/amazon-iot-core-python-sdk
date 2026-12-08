from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.method_not_allowed_exception import MethodNotAllowedException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException

ListNamedShadowsForThingErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | ResourceNotFoundException
    | MethodNotAllowedException
    | ThrottlingException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListNamedShadowsForThingError:
    def map(self, status_code: int, content: bytes) -> ListNamedShadowsForThingErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 405:
                return decode_json[MethodNotAllowedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


list_named_shadows_for_thing_error_mapper: Final[
    ErrorMapper[ListNamedShadowsForThingErrorBody]
] = _ListNamedShadowsForThingError()
