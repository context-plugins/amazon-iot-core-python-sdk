from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_iotwireless_conflict_exception import ApiIotwirelessConflictException
from ..models.api_iotwireless_internal_server_exception import ApiIotwirelessInternalServerException
from ..models.api_iotwireless_resource_not_found_exception import ApiIotwirelessResourceNotFoundException
from ..models.api_iotwireless_throttling_exception import ApiIotwirelessThrottlingException
from ..models.api_iotwireless_validation_exception import ApiIotwirelessValidationException

UntagResourceErrorBody: TypeAlias = (
    ApiIotwirelessValidationException
    | ApiIotwirelessResourceNotFoundException
    | ApiIotwirelessConflictException
    | ApiIotwirelessThrottlingException
    | ApiIotwirelessInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UntagResourceError:
    def map(self, status_code: int, content: bytes) -> UntagResourceErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiIotwirelessValidationException](content)
            case 404:
                return decode_json[ApiIotwirelessResourceNotFoundException](content)
            case 409:
                return decode_json[ApiIotwirelessConflictException](content)
            case 429:
                return decode_json[ApiIotwirelessThrottlingException](content)
            case 500:
                return decode_json[ApiIotwirelessInternalServerException](content)
            case _:
                return RawError(status_code, content)


untag_resource_error_mapper: Final[ErrorMapper[UntagResourceErrorBody]] = _UntagResourceError()
