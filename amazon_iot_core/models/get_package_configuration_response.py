from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .version_update_by_jobs_config import VersionUpdateByJobsConfig, VersionUpdateByJobsConfigDict


class GetPackageConfigurationResponse(SdkBaseModel):
    version_update_by_jobs_config: Optional[VersionUpdateByJobsConfig] = Field(
        default=UNSET, alias="versionUpdateByJobsConfig"
    )


class GetPackageConfigurationResponseDict(TypedDict):
    version_update_by_jobs_config: NotRequired[VersionUpdateByJobsConfigDict]
