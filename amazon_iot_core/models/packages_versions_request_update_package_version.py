from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_aws_io_t_versions_api import ActionAwsIoTVersionsApiOrStr
from .package_version_artifact import PackageVersionArtifact, PackageVersionArtifactDict


class PackagesVersionsRequestUpdatePackageVersion(SdkBaseModel):
    description: Optional[str] = UNSET
    """The package version description."""

    attributes: Optional[dict[str, str]] = UNSET
    """Metadata that can be used to define a package version’s configuration. For example, the Amazon S3 file location,
    configuration options that are being sent to the device or fleet. Note: Attributes can be updated only when the
    package version is in a draft state. The combined size of all the attributes on a package version is limited to
    3KB."""

    artifact: Optional[PackageVersionArtifact] = UNSET
    action: Optional[ActionAwsIoTVersionsApiOrStr] = UNSET
    """The status that the package version should be assigned. For more information, see Package version lifecycle."""

    recipe: Optional[str] = UNSET
    """The inline job document associated with a software package version used for a quick job deployment."""


class PackagesVersionsRequestUpdatePackageVersionDict(TypedDict):
    description: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    artifact: NotRequired[PackageVersionArtifactDict]
    action: NotRequired[ActionAwsIoTVersionsApiOrStr]
    recipe: NotRequired[str]
