from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InfluxDbBatchConfig(SdkBaseModel):
    max_batch_size: Optional[int] = Field(default=UNSET, alias="maxBatchSize")
    """The maximum number of data points to collect in a batch. If you don't specify a value, this limit doesn't apply.
    IoT then closes each batch when another configured limit is reached."""

    max_batch_open_ms: Optional[int] = Field(default=UNSET, alias="maxBatchOpenMs")
    """The maximum length of time, in milliseconds, to keep a batch open before writing it to InfluxDB. If you don't
    specify a value, this limit doesn't apply. IoT then closes each batch when another configured limit is reached."""

    max_batch_size_bytes: Optional[int] = Field(default=UNSET, alias="maxBatchSizeBytes")
    """The maximum size of a batch, in bytes, before IoT writes it to InfluxDB. If you don't specify a value, this limit
    doesn't apply. IoT then closes each batch when another configured limit is reached."""

    batch_across_topics: Optional[bool] = Field(default=UNSET, alias="batchAcrossTopics")
    """Specifies whether to collect data points from different topics into the same batch. If omitted or false, IoT
    batches data points for each topic separately."""


class InfluxDbBatchConfigDict(TypedDict):
    max_batch_size: NotRequired[int]
    max_batch_open_ms: NotRequired[int]
    max_batch_size_bytes: NotRequired[int]
    batch_across_topics: NotRequired[bool]
