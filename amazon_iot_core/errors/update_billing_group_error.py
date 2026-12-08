from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.version_conflict_exception import VersionConflictException

UpdateBillingGroupErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | VersionConflictException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateBillingGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateBillingGroupErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[VersionConflictException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


update_billing_group_error_mapper: Final[ErrorMapper[UpdateBillingGroupErrorBody]] = _UpdateBillingGroupError()
