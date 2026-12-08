from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.certificate_state_exception import CertificateStateException
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.transfer_conflict_exception import TransferConflictException
from ..models.unauthorized_exception import UnauthorizedException

TransferCertificateErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | ResourceNotFoundException
    | CertificateStateException
    | TransferConflictException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _TransferCertificateError:
    def map(self, status_code: int, content: bytes) -> TransferCertificateErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 406:
                return decode_json[CertificateStateException](content)
            case 409:
                return decode_json[TransferConflictException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


transfer_certificate_error_mapper: Final[ErrorMapper[TransferCertificateErrorBody]] = _TransferCertificateError()
