from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateNetworkAnalyzerConfigurationResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the new resource."""

    name: Optional[str] = Field(default=UNSET, alias="Name")


class CreateNetworkAnalyzerConfigurationResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
