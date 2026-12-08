from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IotAnalyticsAction(SdkBaseModel):
    channel_arn: Optional[str] = Field(default=UNSET, alias="channelArn")
    """(deprecated) The ARN of the IoT Analytics channel to which message data will be sent."""

    channel_name: Optional[str] = Field(default=UNSET, alias="channelName")
    """The name of the IoT Analytics channel to which message data will be sent."""

    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")
    """Whether to process the action as a batch. The default value is false. When batchMode is true and the rule SQL
    statement evaluates to an Array, each Array element is delivered as a separate message when passed by
    BatchPutMessage to the IoT Analytics channel. The resulting array can't have more than 100 messages."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the role which has a policy that grants IoT Analytics permission to send message data via IoT
    Analytics (iotanalytics:BatchPutMessage)."""


class IotAnalyticsActionDict(TypedDict):
    channel_arn: NotRequired[str]
    channel_name: NotRequired[str]
    batch_mode: NotRequired[bool]
    role_arn: NotRequired[str]
