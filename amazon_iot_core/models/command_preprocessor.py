from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_json_substitution_command_preprocessor_config import (
    AwsJsonSubstitutionCommandPreprocessorConfig,
    AwsJsonSubstitutionCommandPreprocessorConfigDict,
)


class CommandPreprocessor(SdkBaseModel):
    aws_json_substitution: Optional[AwsJsonSubstitutionCommandPreprocessorConfig] = Field(
        default=UNSET, alias="awsJsonSubstitution"
    )


class CommandPreprocessorDict(TypedDict):
    aws_json_substitution: NotRequired[AwsJsonSubstitutionCommandPreprocessorConfigDict]
