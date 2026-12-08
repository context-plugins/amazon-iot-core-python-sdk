from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_exception import InternalException
from ..models.not_configured_exception import NotConfiguredException
from ..models.service_unavailable_exception import ServiceUnavailableException

GetV2LoggingOptions2ErrorBody: TypeAlias = (
    NotConfiguredException | InternalException | ServiceUnavailableException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetV2LoggingOptions2Error:
    def map(self, status_code: int, content: bytes) -> GetV2LoggingOptions2ErrorBody:
        match status_code:
            case 404:
                return decode_json[NotConfiguredException](content)
            case 500:
                return decode_json[InternalException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


get_v2_logging_options2_error_mapper: Final[ErrorMapper[GetV2LoggingOptions2ErrorBody]] = _GetV2LoggingOptions2Error()
