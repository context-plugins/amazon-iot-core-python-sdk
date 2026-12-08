from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.output_format import OutputFormatOrStr


class AwsJsonSubstitutionCommandPreprocessorConfig(SdkBaseModel):
    output_format: OutputFormatOrStr = Field(alias="outputFormat")
    """Converts the command preprocessor result to the format defined by this parameter, before sending it to the
    device."""


class AwsJsonSubstitutionCommandPreprocessorConfigDict(TypedDict):
    output_format: OutputFormatOrStr
