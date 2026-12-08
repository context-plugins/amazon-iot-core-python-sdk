from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_config import BatchConfig, BatchConfigDict
from .http_action_header import HttpActionHeader, HttpActionHeaderDict
from .http_authorization import HttpAuthorization, HttpAuthorizationDict


class HttpAction(SdkBaseModel):
    url: str
    """The endpoint URL. If substitution templates are used in the URL, you must also specify a confirmationUrl. If this
    is a new destination, a new TopicRuleDestination is created if possible."""

    confirmation_url: Optional[str] = Field(default=UNSET, alias="confirmationUrl")
    """The URL to which IoT sends a confirmation message. The value of the confirmation URL must be a prefix of the
    endpoint URL. If you do not specify a confirmation URL IoT uses the endpoint URL as the confirmation URL. If you use
    substitution templates in the confirmationUrl, you must create and enable topic rule destinations that match each
    possible value of the substitution template before traffic is allowed to your endpoint URL."""

    headers: Optional[list[HttpActionHeader]] = UNSET
    """The HTTP headers to send with the message data."""

    auth: Optional[HttpAuthorization] = UNSET
    enable_batching: Optional[bool] = Field(default=UNSET, alias="enableBatching")
    """Whether to process the HTTP action messages into a single request. Value can be true or false."""

    batch_config: Optional[BatchConfig] = Field(default=UNSET, alias="batchConfig")


class HttpActionDict(TypedDict):
    url: str
    confirmation_url: NotRequired[str]
    headers: NotRequired[list[HttpActionHeaderDict]]
    auth: NotRequired[HttpAuthorizationDict]
    enable_batching: NotRequired[bool]
    batch_config: NotRequired[BatchConfigDict]
