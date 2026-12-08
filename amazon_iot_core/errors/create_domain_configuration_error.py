from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.certificate_validation_exception import CertificateValidationException
from ..models.internal_failure_exception import InternalFailureException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_already_exists_exception import ResourceAlreadyExistsException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException

CreateDomainConfigurationErrorBody: TypeAlias = (
    CertificateValidationException
    | UnauthorizedException
    | ResourceAlreadyExistsException
    | LimitExceededException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateDomainConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateDomainConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[CertificateValidationException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 409:
                return decode_json[ResourceAlreadyExistsException](content)
            case 410:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


create_domain_configuration_error_mapper: Final[
    ErrorMapper[CreateDomainConfigurationErrorBody]
] = _CreateDomainConfigurationError()
