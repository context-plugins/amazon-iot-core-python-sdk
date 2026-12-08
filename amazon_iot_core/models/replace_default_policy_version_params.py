from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReplaceDefaultPolicyVersionParams(SdkBaseModel):
    template_name: Literal["BLANK_POLICY"] = Field(default="BLANK_POLICY", alias="templateName")
    """The name of the template to be applied. The only supported value is BLANK_POLICY."""


class ReplaceDefaultPolicyVersionParamsDict(TypedDict):
    template_name: Literal["BLANK_POLICY"]
