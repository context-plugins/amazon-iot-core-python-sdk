from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecurityProfileTarget(SdkBaseModel):
    arn: str
    """The ARN of the security profile."""


class SecurityProfileTargetDict(TypedDict):
    arn: str
