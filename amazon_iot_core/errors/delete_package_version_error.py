from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

DeletePackageVersionErrorBody: TypeAlias = ThrottlingException | InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _DeletePackageVersionError:
    def map(self, status_code: int, content: bytes) -> DeletePackageVersionErrorBody:
        match status_code:
            case 400:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_package_version_error_mapper: Final[ErrorMapper[DeletePackageVersionErrorBody]] = _DeletePackageVersionError()
