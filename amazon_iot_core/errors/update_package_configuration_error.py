from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

UpdatePackageConfigurationErrorBody: TypeAlias = (
    ThrottlingException | ConflictException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdatePackageConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdatePackageConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[ThrottlingException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


update_package_configuration_error_mapper: Final[
    ErrorMapper[UpdatePackageConfigurationErrorBody]
] = _UpdatePackageConfigurationError()
