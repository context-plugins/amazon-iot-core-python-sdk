from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_exception import InternalException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.service_unavailable_exception import ServiceUnavailableException

SetV2LoggingOptionsErrorBody: TypeAlias = (
    InvalidRequestException | InternalException | ServiceUnavailableException | RawError
)


@dataclass(frozen=True, slots=True)
class _SetV2LoggingOptionsError:
    def map(self, status_code: int, content: bytes) -> SetV2LoggingOptionsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 500:
                return decode_json[InternalException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


set_v2_logging_options_error_mapper: Final[ErrorMapper[SetV2LoggingOptionsErrorBody]] = _SetV2LoggingOptionsError()
