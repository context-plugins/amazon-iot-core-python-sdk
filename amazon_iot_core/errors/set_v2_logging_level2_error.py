from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_exception import InternalException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.not_configured_exception import NotConfiguredException
from ..models.service_unavailable_exception import ServiceUnavailableException

SetV2LoggingLevel2ErrorBody: TypeAlias = (
    InvalidRequestException
    | NotConfiguredException
    | LimitExceededException
    | InternalException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SetV2LoggingLevel2Error:
    def map(self, status_code: int, content: bytes) -> SetV2LoggingLevel2ErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[NotConfiguredException](content)
            case 410:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


set_v2_logging_level2_error_mapper: Final[ErrorMapper[SetV2LoggingLevel2ErrorBody]] = _SetV2LoggingLevel2Error()
