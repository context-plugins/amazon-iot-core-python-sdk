from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_iotdeviceadvisor_internal_server_exception import ApiIotdeviceadvisorInternalServerException
from ..models.api_iotdeviceadvisor_resource_not_found_exception import ApiIotdeviceadvisorResourceNotFoundException
from ..models.api_iotdeviceadvisor_validation_exception import ApiIotdeviceadvisorValidationException

ListTagsForResourceAwsIoTTagsApiErrorBody: TypeAlias = (
    ApiIotdeviceadvisorValidationException
    | ApiIotdeviceadvisorResourceNotFoundException
    | ApiIotdeviceadvisorInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListTagsForResourceAwsIoTTagsApiError:
    def map(self, status_code: int, content: bytes) -> ListTagsForResourceAwsIoTTagsApiErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiIotdeviceadvisorValidationException](content)
            case 404:
                return decode_json[ApiIotdeviceadvisorResourceNotFoundException](content)
            case 500:
                return decode_json[ApiIotdeviceadvisorInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource_aws_io_t_tags_api_error_mapper: Final[
    ErrorMapper[ListTagsForResourceAwsIoTTagsApiErrorBody]
] = _ListTagsForResourceAwsIoTTagsApiError()
