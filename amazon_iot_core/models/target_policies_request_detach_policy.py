from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetPoliciesRequestDetachPolicy(SdkBaseModel):
    target: str
    """The target from which the policy will be detached."""


class TargetPoliciesRequestDetachPolicyDict(TypedDict):
    target: str
