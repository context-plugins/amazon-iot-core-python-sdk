from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirehoseAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The IAM role that grants access to the Amazon Kinesis Firehose stream."""

    delivery_stream_name: str = Field(alias="deliveryStreamName")
    """The delivery stream name."""

    separator: Optional[str] = UNSET
    r"""A character separator that will be used to separate records written to the Firehose stream. Valid values are:
    '\n' (newline), '\t' (tab), '\r\n' (Windows newline), ',' (comma)."""

    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")
    """Whether to deliver the Kinesis Data Firehose stream as a batch by using PutRecordBatch . The default value is
    false. When batchMode is true and the rule's SQL statement evaluates to an Array, each Array element forms one
    record in the PutRecordBatch request. The resulting array can't have more than 500 records."""


class FirehoseActionDict(TypedDict):
    role_arn: str
    delivery_stream_name: str
    separator: NotRequired[str]
    batch_mode: NotRequired[bool]
