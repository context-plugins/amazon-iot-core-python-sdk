from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_versions_api import StatusAwsIoTVersionsApiOrStr


class PackageVersionSummary(SdkBaseModel):
    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the associated software package."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The name of the target package version."""

    status: Optional[StatusAwsIoTVersionsApiOrStr] = UNSET
    """The status of the package version. For more information, see Package version lifecycle."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date that the package version was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date that the package version was last updated."""


class PackageVersionSummaryDict(TypedDict):
    package_name: NotRequired[str]
    version_name: NotRequired[str]
    status: NotRequired[StatusAwsIoTVersionsApiOrStr]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
