from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_exception import InternalException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.not_configured_exception import NotConfiguredException
from ..models.service_unavailable_exception import ServiceUnavailableException

ListV2LoggingLevels2ErrorBody: TypeAlias = (
    InvalidRequestException | NotConfiguredException | InternalException | ServiceUnavailableException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListV2LoggingLevels2Error:
    def map(self, status_code: int, content: bytes) -> ListV2LoggingLevels2ErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[NotConfiguredException](content)
            case 500:
                return decode_json[InternalException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


list_v2_logging_levels2_error_mapper: Final[ErrorMapper[ListV2LoggingLevels2ErrorBody]] = _ListV2LoggingLevels2Error()
