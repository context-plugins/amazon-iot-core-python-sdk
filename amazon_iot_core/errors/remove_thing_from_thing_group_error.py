from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException

RemoveThingFromThingGroupErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _RemoveThingFromThingGroupError:
    def map(self, status_code: int, content: bytes) -> RemoveThingFromThingGroupErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


remove_thing_from_thing_group_error_mapper: Final[
    ErrorMapper[RemoveThingFromThingGroupErrorBody]
] = _RemoveThingFromThingGroupError()
