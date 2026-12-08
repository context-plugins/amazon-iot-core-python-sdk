from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.certificate_validation_exception import CertificateValidationException
from ..models.data_jobs_iot_invalid_state_transition_exception import DataJobsIotInvalidStateTransitionException
from ..models.data_jobs_iot_throttling_exception import DataJobsIotThrottlingException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException

UpdateJobExecutionErrorBody: TypeAlias = (
    CertificateValidationException
    | ResourceNotFoundException
    | DataJobsIotInvalidStateTransitionException
    | DataJobsIotThrottlingException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateJobExecutionError:
    def map(self, status_code: int, content: bytes) -> UpdateJobExecutionErrorBody:
        match status_code:
            case 400:
                return decode_json[CertificateValidationException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[DataJobsIotInvalidStateTransitionException](content)
            case 429:
                return decode_json[DataJobsIotThrottlingException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


update_job_execution_error_mapper: Final[ErrorMapper[UpdateJobExecutionErrorBody]] = _UpdateJobExecutionError()
