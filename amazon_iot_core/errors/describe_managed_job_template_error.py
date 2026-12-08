from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException

DescribeManagedJobTemplateErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeManagedJobTemplateError:
    def map(self, status_code: int, content: bytes) -> DescribeManagedJobTemplateErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_managed_job_template_error_mapper: Final[
    ErrorMapper[DescribeManagedJobTemplateErrorBody]
] = _DescribeManagedJobTemplateError()
