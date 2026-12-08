from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException

CreatePackageVersionErrorBody: TypeAlias = (
    ThrottlingException | ServiceQuotaExceededException | ConflictException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreatePackageVersionError:
    def map(self, status_code: int, content: bytes) -> CreatePackageVersionErrorBody:
        match status_code:
            case 400:
                return decode_json[ThrottlingException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


create_package_version_error_mapper: Final[ErrorMapper[CreatePackageVersionErrorBody]] = _CreatePackageVersionError()
