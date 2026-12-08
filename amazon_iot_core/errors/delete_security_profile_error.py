from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.version_conflict_exception import VersionConflictException

DeleteSecurityProfileErrorBody: TypeAlias = (
    InvalidRequestException | VersionConflictException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteSecurityProfileError:
    def map(self, status_code: int, content: bytes) -> DeleteSecurityProfileErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 409:
                return decode_json[VersionConflictException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


delete_security_profile_error_mapper: Final[ErrorMapper[DeleteSecurityProfileErrorBody]] = _DeleteSecurityProfileError()
