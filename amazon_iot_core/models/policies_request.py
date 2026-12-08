from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PoliciesRequest(SdkBaseModel):
    policy_document: str = Field(alias="policyDocument")
    """The JSON document that describes the policy. policyDocument must have a minimum length of 1, with a maximum
    length of 2048, excluding whitespace."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the policy. For URI Request parameters use format:
    ...key1=value1&key2=value2... For the CLI command-line parameter use format: &&tags "key1=value1&key2=value2..." For
    the cli-input-json file use format: "tags": "key1=value1&key2=value2..."
    """


class PoliciesRequestDict(TypedDict):
    policy_document: str
    tags: NotRequired[list[TagModelDict]]
