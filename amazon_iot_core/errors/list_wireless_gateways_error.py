from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.api_iotwireless_internal_server_exception import ApiIotwirelessInternalServerException
from ..models.api_iotwireless_throttling_exception import ApiIotwirelessThrottlingException
from ..models.api_iotwireless_validation_exception import ApiIotwirelessValidationException

ListWirelessGatewaysErrorBody: TypeAlias = (
    ApiIotwirelessValidationException
    | AccessDeniedException
    | ApiIotwirelessThrottlingException
    | ApiIotwirelessInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListWirelessGatewaysError:
    def map(self, status_code: int, content: bytes) -> ListWirelessGatewaysErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiIotwirelessValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ApiIotwirelessThrottlingException](content)
            case 500:
                return decode_json[ApiIotwirelessInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_wireless_gateways_error_mapper: Final[ErrorMapper[ListWirelessGatewaysErrorBody]] = _ListWirelessGatewaysError()
