from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpenSearchAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN that has access to OpenSearch."""

    endpoint: str
    """The endpoint of your OpenSearch domain."""

    index: str
    """The OpenSearch index where you want to store your data."""

    type_: str = Field(alias="type")
    """The type of document you are storing."""

    id: str
    """The unique identifier for the document you are storing."""


class OpenSearchActionDict(TypedDict):
    role_arn: str
    endpoint: str
    index: str
    type_: str
    id: str
