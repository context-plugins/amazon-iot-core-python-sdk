from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PoliciesVersionRequest(SdkBaseModel):
    policy_document: str = Field(alias="policyDocument")
    """The JSON document that describes the policy. Minimum length of 1. Maximum length of 2048, excluding
    whitespace."""


class PoliciesVersionRequestDict(TypedDict):
    policy_document: str
