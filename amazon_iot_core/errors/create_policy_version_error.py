from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.unauthorized_exception import UnauthorizedException
from ..models.versions_limit_exceeded_exception import VersionsLimitExceededException

CreatePolicyVersionErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | ResourceNotFoundException
    | VersionsLimitExceededException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreatePolicyVersionError:
    def map(self, status_code: int, content: bytes) -> CreatePolicyVersionErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[VersionsLimitExceededException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


create_policy_version_error_mapper: Final[ErrorMapper[CreatePolicyVersionErrorBody]] = _CreatePolicyVersionError()
