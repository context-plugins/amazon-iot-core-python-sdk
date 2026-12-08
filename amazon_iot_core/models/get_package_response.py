from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetPackageResponse(SdkBaseModel):
    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the software package."""

    package_arn: Optional[str] = Field(default=UNSET, alias="packageArn")
    """The ARN for the package."""

    description: Optional[str] = UNSET
    """The package description."""

    default_version_name: Optional[str] = Field(default=UNSET, alias="defaultVersionName")
    """The name of the default package version."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the package was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date when the package was last updated."""


class GetPackageResponseDict(TypedDict):
    package_name: NotRequired[str]
    package_arn: NotRequired[str]
    description: NotRequired[str]
    default_version_name: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
