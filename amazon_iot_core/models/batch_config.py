from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchConfig(SdkBaseModel):
    max_batch_open_ms: Optional[int] = Field(default=UNSET, alias="maxBatchOpenMs")
    """The maximum amount of time (in milliseconds) that an outgoing call waits for other calls with which it batches
    messages of the same type. The higher the setting, the longer the latency of the batched HTTP Action will be."""

    max_batch_size: Optional[int] = Field(default=UNSET, alias="maxBatchSize")
    """The maximum number of messages that are batched together in a single action execution."""

    max_batch_size_bytes: Optional[int] = Field(default=UNSET, alias="maxBatchSizeBytes")
    """Maximum size of a message batch, in bytes."""

    batch_across_topics: Optional[bool] = Field(default=UNSET, alias="batchAcrossTopics")
    """Whether to allow batching messages from different MQTT topics into a single HTTP request. By default, only
    messages from the same topic are batched together. The default value is false. When batchAcrossTopics is enabled,
    the error payload format changes: the topic field moves from the top level to inside each entry in the
    payloadsWithMetadata array, since each message in the batch may originate from a different topic. Messages are
    always batched within the scope of the same account, rule name, target HTTP endpoint URL, and billing group.
    Messages that differ in any of these attributes are neve"""


class BatchConfigDict(TypedDict):
    max_batch_open_ms: NotRequired[int]
    max_batch_size: NotRequired[int]
    max_batch_size_bytes: NotRequired[int]
    batch_across_topics: NotRequired[bool]
