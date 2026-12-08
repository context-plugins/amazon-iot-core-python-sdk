from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProvisioningTemplatesVersionsRequest(SdkBaseModel):
    template_body: str = Field(alias="templateBody")
    """The JSON formatted contents of the provisioning template."""


class ProvisioningTemplatesVersionsRequestDict(TypedDict):
    template_body: str
