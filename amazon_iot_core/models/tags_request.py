from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagsRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource."""

    tags: list[TagModel]
    """The new or modified tags for the resource."""


class TagsRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
