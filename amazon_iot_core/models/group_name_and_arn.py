from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupNameAndArn(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    """The group name."""

    group_arn: Optional[str] = Field(default=UNSET, alias="groupArn")
    """The group ARN."""


class GroupNameAndArnDict(TypedDict):
    group_name: NotRequired[str]
    group_arn: NotRequired[str]
