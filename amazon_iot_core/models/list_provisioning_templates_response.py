from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provisioning_template_summary import ProvisioningTemplateSummary, ProvisioningTemplateSummaryDict


class ListProvisioningTemplatesResponse(SdkBaseModel):
    templates: Optional[list[ProvisioningTemplateSummary]] = UNSET
    """A list of provisioning templates"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next set of results."""


class ListProvisioningTemplatesResponseDict(TypedDict):
    templates: NotRequired[list[ProvisioningTemplateSummaryDict]]
    next_token: NotRequired[str]
