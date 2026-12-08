from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePackageResponse(SdkBaseModel):
    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the software package."""

    package_arn: Optional[str] = Field(default=UNSET, alias="packageArn")
    """The Amazon Resource Name (ARN) for the package."""

    description: Optional[str] = UNSET
    """The package description."""


class CreatePackageResponseDict(TypedDict):
    package_name: NotRequired[str]
    package_arn: NotRequired[str]
    description: NotRequired[str]
