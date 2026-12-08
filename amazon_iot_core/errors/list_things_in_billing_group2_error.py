from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException

ListThingsInBillingGroup2ErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListThingsInBillingGroup2Error:
    def map(self, status_code: int, content: bytes) -> ListThingsInBillingGroup2ErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


list_things_in_billing_group2_error_mapper: Final[
    ErrorMapper[ListThingsInBillingGroup2ErrorBody]
] = _ListThingsInBillingGroup2Error()
