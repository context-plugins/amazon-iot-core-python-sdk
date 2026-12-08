from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflicting_resource_update_exception import ConflictingResourceUpdateException
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.unauthorized_exception import UnauthorizedException

DeleteProvisioningTemplateVersion2ErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | ResourceNotFoundException
    | ConflictingResourceUpdateException
    | InternalFailureException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteProvisioningTemplateVersion2Error:
    def map(self, status_code: int, content: bytes) -> DeleteProvisioningTemplateVersion2ErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictingResourceUpdateException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


delete_provisioning_template_version2_error_mapper: Final[
    ErrorMapper[DeleteProvisioningTemplateVersion2ErrorBody]
] = _DeleteProvisioningTemplateVersion2Error()
