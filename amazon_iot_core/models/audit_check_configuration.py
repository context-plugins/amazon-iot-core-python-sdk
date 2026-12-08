from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuditCheckConfiguration(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """True if this audit check is enabled for this account."""

    configuration: Optional[dict[str, str]] = UNSET
    """A structure containing the configName and corresponding configValue for configuring audit checks."""


class AuditCheckConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    configuration: NotRequired[dict[str, str]]
