from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sbom_validation_status import SbomValidationStatusOrStr
from .sbom import Sbom, SbomDict


class AssociateSbomWithPackageVersionResponse(SdkBaseModel):
    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the new software package."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The name of the new package version."""

    sbom: Optional[Sbom] = UNSET
    sbom_validation_status: Optional[SbomValidationStatusOrStr] = Field(default=UNSET, alias="sbomValidationStatus")
    """The status of the initial validation for the software bill of materials against the Software Package Data
    Exchange (SPDX) and CycloneDX industry standard formats."""


class AssociateSbomWithPackageVersionResponseDict(TypedDict):
    package_name: NotRequired[str]
    version_name: NotRequired[str]
    sbom: NotRequired[SbomDict]
    sbom_validation_status: NotRequired[SbomValidationStatusOrStr]
