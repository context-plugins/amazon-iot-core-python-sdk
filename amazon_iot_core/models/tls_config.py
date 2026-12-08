from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TlsConfig(SdkBaseModel):
    security_policy: Optional[str] = Field(default=UNSET, alias="securityPolicy")
    """The security policy for a domain configuration. For more information, see Security policies in the Amazon Web
    Services IoT Core developer guide."""


class TlsConfigDict(TypedDict):
    security_policy: NotRequired[str]
