from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequestTagResource(SdkBaseModel):
    tags: dict[str, str]
    """The tags to be attached to the IoT Device Advisor resource."""


class TagsRequestTagResourceDict(TypedDict):
    tags: dict[str, str]
