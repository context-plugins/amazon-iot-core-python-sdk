from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_failure_exception import InternalFailureException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException

GetBehaviorModelTrainingSummariesErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | InternalFailureException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetBehaviorModelTrainingSummariesError:
    def map(self, status_code: int, content: bytes) -> GetBehaviorModelTrainingSummariesErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


get_behavior_model_training_summaries_error_mapper: Final[
    ErrorMapper[GetBehaviorModelTrainingSummariesErrorBody]
] = _GetBehaviorModelTrainingSummariesError()
