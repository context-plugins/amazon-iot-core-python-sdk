from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsForResourceAwsIoTTagsApiPostErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsForResourceAwsIoTTagsApiPostError:
    def map(self, status_code: int, content: bytes) -> ListTagsForResourceAwsIoTTagsApiPostErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource_aws_io_t_tags_api_post_error_mapper: Final[
    ErrorMapper[ListTagsForResourceAwsIoTTagsApiPostErrorBody]
] = _ListTagsForResourceAwsIoTTagsApiPostError()
