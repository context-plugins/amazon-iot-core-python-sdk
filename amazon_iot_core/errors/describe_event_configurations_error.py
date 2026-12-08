from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.throttling_exception import ThrottlingException

DescribeEventConfigurationsErrorBody: TypeAlias = ThrottlingException | InternalFailureException | RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventConfigurationsError:
    def map(self, status_code: int, content: bytes) -> DescribeEventConfigurationsErrorBody:
        match status_code:
            case 400:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


describe_event_configurations_error_mapper: Final[
    ErrorMapper[DescribeEventConfigurationsErrorBody]
] = _DescribeEventConfigurationsError()
