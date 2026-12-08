from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecurityProfileIdentifier(SdkBaseModel):
    name: str
    """The name you've given to the security profile."""

    arn: str
    """The ARN of the security profile."""


class SecurityProfileIdentifierDict(TypedDict):
    name: str
    arn: str
