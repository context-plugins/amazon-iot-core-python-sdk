from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.sbom_validation_status_aws_io_t_versions_api import SbomValidationStatusAwsIoTVersionsApiOrStr
from .enums.status_get_package_version_response import StatusGetPackageVersionResponseOrStr
from .package_version_artifact import PackageVersionArtifact, PackageVersionArtifactDict
from .sbom import Sbom, SbomDict


class GetPackageVersionResponse(SdkBaseModel):
    package_version_arn: Optional[str] = Field(default=UNSET, alias="packageVersionArn")
    """The ARN for the package version."""

    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the software package."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The name of the package version."""

    description: Optional[str] = UNSET
    """The package version description."""

    attributes: Optional[dict[str, str]] = UNSET
    """Metadata that were added to the package version that can be used to define a package version’s configuration."""

    artifact: Optional[PackageVersionArtifact] = UNSET
    status: Optional[StatusGetPackageVersionResponseOrStr] = UNSET
    """The status associated to the package version. For more information, see Package version lifecycle."""

    error_reason: Optional[str] = Field(default=UNSET, alias="errorReason")
    """Error reason for a package version failure during creation or update."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when the package version was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date when the package version was last updated."""

    sbom: Optional[Sbom] = UNSET
    sbom_validation_status: Optional[SbomValidationStatusAwsIoTVersionsApiOrStr] = Field(
        default=UNSET, alias="sbomValidationStatus"
    )
    """The status of the validation for a new software bill of materials added to a software package version."""

    recipe: Optional[str] = UNSET
    """The inline job document associated with a software package version used for a quick job deployment."""


class GetPackageVersionResponseDict(TypedDict):
    package_version_arn: NotRequired[str]
    package_name: NotRequired[str]
    version_name: NotRequired[str]
    description: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    artifact: NotRequired[PackageVersionArtifactDict]
    status: NotRequired[StatusGetPackageVersionResponseOrStr]
    error_reason: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    sbom: NotRequired[SbomDict]
    sbom_validation_status: NotRequired[SbomValidationStatusAwsIoTVersionsApiOrStr]
    recipe: NotRequired[str]
