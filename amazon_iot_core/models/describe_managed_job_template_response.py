from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_parameter import DocumentParameter, DocumentParameterDict


class DescribeManagedJobTemplateResponse(SdkBaseModel):
    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    """The unique name of a managed template, such as AWS-Reboot."""

    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    """The unique Amazon Resource Name (ARN) of the managed template."""

    description: Optional[str] = UNSET
    """The unique description of a managed template."""

    template_version: Optional[str] = Field(default=UNSET, alias="templateVersion")
    """The version for a managed template."""

    environments: Optional[list[str]] = UNSET
    """A list of environments that are supported with the managed job template."""

    document_parameters: Optional[list[DocumentParameter]] = Field(default=UNSET, alias="documentParameters")
    """A map of key-value pairs that you can use as guidance to specify the inputs for creating a job from a managed
    template. documentParameters can only be used when creating jobs from Amazon Web Services managed templates. This
    parameter can't be used with custom job templates or to create jobs from them."""

    document: Optional[str] = UNSET
    """The document schema for a managed job template."""


class DescribeManagedJobTemplateResponseDict(TypedDict):
    template_name: NotRequired[str]
    template_arn: NotRequired[str]
    description: NotRequired[str]
    template_version: NotRequired[str]
    environments: NotRequired[list[str]]
    document_parameters: NotRequired[list[DocumentParameterDict]]
    document: NotRequired[str]
