from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PackagesRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A summary of the package being created. This can be used to outline the package's contents or purpose."""

    tags: Optional[dict[str, str]] = UNSET
    """Metadata that can be used to manage the package."""


class PackagesRequestDict(TypedDict):
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
