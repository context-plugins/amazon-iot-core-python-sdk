from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_already_exists_exception import ResourceAlreadyExistsException

CreateSecurityProfileErrorBody: TypeAlias = (
    InvalidRequestException | ResourceAlreadyExistsException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateSecurityProfileError:
    def map(self, status_code: int, content: bytes) -> CreateSecurityProfileErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 409:
                return decode_json[ResourceAlreadyExistsException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


create_security_profile_error_mapper: Final[ErrorMapper[CreateSecurityProfileErrorBody]] = _CreateSecurityProfileError()
