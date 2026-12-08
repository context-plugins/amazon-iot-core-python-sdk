from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException

ListMitigationActionsErrorBody: TypeAlias = InvalidRequestException | InternalFailureException | RawError


@dataclass(frozen=True, slots=True)
class _ListMitigationActionsError:
    def map(self, status_code: int, content: bytes) -> ListMitigationActionsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


list_mitigation_actions_error_mapper: Final[ErrorMapper[ListMitigationActionsErrorBody]] = _ListMitigationActionsError()
