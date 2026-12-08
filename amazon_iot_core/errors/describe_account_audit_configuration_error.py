from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.throttling_exception import ThrottlingException

DescribeAccountAuditConfigurationErrorBody: TypeAlias = ThrottlingException | InternalFailureException | RawError


@dataclass(frozen=True, slots=True)
class _DescribeAccountAuditConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeAccountAuditConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


describe_account_audit_configuration_error_mapper: Final[
    ErrorMapper[DescribeAccountAuditConfigurationErrorBody]
] = _DescribeAccountAuditConfigurationError()
