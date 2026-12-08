from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedJobTemplateSummary(SdkBaseModel):
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    """The Amazon Resource Name (ARN) for a managed template."""

    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    """The unique Name for a managed template."""

    description: Optional[str] = UNSET
    """The description for a managed template."""

    environments: Optional[list[str]] = UNSET
    """A list of environments that are supported with the managed job template."""

    template_version: Optional[str] = Field(default=UNSET, alias="templateVersion")
    """The version for a managed template."""


class ManagedJobTemplateSummaryDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    description: NotRequired[str]
    environments: NotRequired[list[str]]
    template_version: NotRequired[str]
