from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflicting_resource_update_exception import ConflictingResourceUpdateException
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.unauthorized_exception import UnauthorizedException

DeleteProvisioningTemplateVersionErrorBody: TypeAlias = (
    InvalidRequestException
    | UnauthorizedException
    | ResourceNotFoundException
    | ConflictingResourceUpdateException
    | InternalFailureException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteProvisioningTemplateVersionError:
    def map(self, status_code: int, content: bytes) -> DeleteProvisioningTemplateVersionErrorBody:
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


delete_provisioning_template_version_error_mapper: Final[
    ErrorMapper[DeleteProvisioningTemplateVersionErrorBody]
] = _DeleteProvisioningTemplateVersionError()
