from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_version_artifact import PackageVersionArtifact, PackageVersionArtifactDict


class PackagesVersionsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A summary of the package version being created. This can be used to outline the package's contents or purpose."""

    attributes: Optional[dict[str, str]] = UNSET
    """Metadata that can be used to define a package version’s configuration. For example, the S3 file location,
    configuration options that are being sent to the device or fleet. The combined size of all the attributes on a
    package version is limited to 3KB."""

    artifact: Optional[PackageVersionArtifact] = UNSET
    recipe: Optional[str] = UNSET
    """The inline job document associated with a software package version used for a quick job deployment."""

    tags: Optional[dict[str, str]] = UNSET
    """Metadata that can be used to manage the package version."""


class PackagesVersionsRequestDict(TypedDict):
    description: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    artifact: NotRequired[PackageVersionArtifactDict]
    recipe: NotRequired[str]
    tags: NotRequired[dict[str, str]]
