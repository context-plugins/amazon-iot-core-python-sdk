from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PublishFindingToSnsParams(SdkBaseModel):
    topic_arn: str = Field(alias="topicArn")
    """The ARN of the topic to which you want to publish the findings."""


class PublishFindingToSnsParamsDict(TypedDict):
    topic_arn: str
