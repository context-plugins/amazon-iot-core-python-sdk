from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PackagesRequestUpdatePackage(SdkBaseModel):
    description: Optional[str] = UNSET
    """The package description."""

    default_version_name: Optional[str] = Field(default=UNSET, alias="defaultVersionName")
    """The name of the default package version. Note: You cannot name a defaultVersion and set unsetDefaultVersion equal
    to true at the same time."""

    unset_default_version: Optional[bool] = Field(default=UNSET, alias="unsetDefaultVersion")
    """Indicates whether you want to remove the named default package version from the software package. Set as true to
    remove the default package version. Note: You cannot name a defaultVersion and set unsetDefaultVersion equal to true
    at the same time."""


class PackagesRequestUpdatePackageDict(TypedDict):
    description: NotRequired[str]
    default_version_name: NotRequired[str]
    unset_default_version: NotRequired[bool]
