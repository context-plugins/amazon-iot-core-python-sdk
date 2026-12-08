from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException

DescribeEncryptionConfigurationErrorBody: TypeAlias = (
    InvalidRequestException | UnauthorizedException | InternalFailureException | ServiceUnavailableException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeEncryptionConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeEncryptionConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


describe_encryption_configuration_error_mapper: Final[
    ErrorMapper[DescribeEncryptionConfigurationErrorBody]
] = _DescribeEncryptionConfigurationError()
