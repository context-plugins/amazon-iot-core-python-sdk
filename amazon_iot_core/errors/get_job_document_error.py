from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException

GetJobDocumentErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetJobDocumentError:
    def map(self, status_code: int, content: bytes) -> GetJobDocumentErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


get_job_document_error_mapper: Final[ErrorMapper[GetJobDocumentErrorBody]] = _GetJobDocumentError()
