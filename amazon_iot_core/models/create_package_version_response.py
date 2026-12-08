from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_io_t_versions_api import StatusAwsIoTVersionsApiOrStr


class CreatePackageVersionResponse(SdkBaseModel):
    package_version_arn: Optional[str] = Field(default=UNSET, alias="packageVersionArn")
    """The Amazon Resource Name (ARN) for the package."""

    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the associated software package."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The name of the new package version."""

    description: Optional[str] = UNSET
    """The package version description."""

    attributes: Optional[dict[str, str]] = UNSET
    """Metadata that were added to the package version that can be used to define a package version’s configuration."""

    status: Optional[StatusAwsIoTVersionsApiOrStr] = UNSET
    """The status of the package version. For more information, see Package version lifecycle."""

    error_reason: Optional[str] = Field(default=UNSET, alias="errorReason")
    """Error reason for a package version failure during creation or update."""


class CreatePackageVersionResponseDict(TypedDict):
    package_version_arn: NotRequired[str]
    package_name: NotRequired[str]
    version_name: NotRequired[str]
    description: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    status: NotRequired[StatusAwsIoTVersionsApiOrStr]
    error_reason: NotRequired[str]
