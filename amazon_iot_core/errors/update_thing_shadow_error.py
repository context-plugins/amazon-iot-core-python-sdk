from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.data_ats_iot_conflict_exception import DataAtsIotConflictException
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.method_not_allowed_exception import MethodNotAllowedException
from ..models.request_entity_too_large_exception import RequestEntityTooLargeException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException
from ..models.unsupported_document_encoding_exception import UnsupportedDocumentEncodingException

UpdateThingShadowErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | MethodNotAllowedException
    | DataAtsIotConflictException
    | RequestEntityTooLargeException
    | UnsupportedDocumentEncodingException
    | ThrottlingException
    | InternalFailureException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateThingShadowError:
    def map(self, status_code: int, content: bytes) -> UpdateThingShadowErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 405:
                return decode_json[MethodNotAllowedException](content)
            case 409:
                return decode_json[DataAtsIotConflictException](content)
            case 413:
                return decode_json[RequestEntityTooLargeException](content)
            case 415:
                return decode_json[UnsupportedDocumentEncodingException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


update_thing_shadow_error_mapper: Final[ErrorMapper[UpdateThingShadowErrorBody]] = _UpdateThingShadowError()
