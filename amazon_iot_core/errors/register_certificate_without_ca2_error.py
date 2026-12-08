from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.certificate_state_exception import CertificateStateException
from ..models.certificate_validation_exception import CertificateValidationException
from ..models.internal_failure_exception import InternalFailureException
from ..models.resource_already_exists_exception import ResourceAlreadyExistsException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException

RegisterCertificateWithoutCa2ErrorBody: TypeAlias = (
    CertificateValidationException
    | UnauthorizedException
    | CertificateStateException
    | ResourceAlreadyExistsException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _RegisterCertificateWithoutCa2Error:
    def map(self, status_code: int, content: bytes) -> RegisterCertificateWithoutCa2ErrorBody:
        match status_code:
            case 400:
                return decode_json[CertificateValidationException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 406:
                return decode_json[CertificateStateException](content)
            case 409:
                return decode_json[ResourceAlreadyExistsException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


register_certificate_without_ca2_error_mapper: Final[
    ErrorMapper[RegisterCertificateWithoutCa2ErrorBody]
] = _RegisterCertificateWithoutCa2Error()
