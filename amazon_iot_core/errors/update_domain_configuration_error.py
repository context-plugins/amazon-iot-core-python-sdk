from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.certificate_validation_exception import CertificateValidationException
from ..models.internal_failure_exception import InternalFailureException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException

UpdateDomainConfigurationErrorBody: TypeAlias = (
    CertificateValidationException
    | UnauthorizedException
    | ResourceNotFoundException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateDomainConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateDomainConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[CertificateValidationException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


update_domain_configuration_error_mapper: Final[
    ErrorMapper[UpdateDomainConfigurationErrorBody]
] = _UpdateDomainConfigurationError()
