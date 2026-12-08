from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .effective_policy import EffectivePolicy, EffectivePolicyDict


class GetEffectivePoliciesResponse(SdkBaseModel):
    effective_policies: Optional[list[EffectivePolicy]] = Field(default=UNSET, alias="effectivePolicies")
    """The effective policies."""


class GetEffectivePoliciesResponseDict(TypedDict):
    effective_policies: NotRequired[list[EffectivePolicyDict]]
