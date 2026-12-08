from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_code_signing import CustomCodeSigning, CustomCodeSigningDict
from .start_signing_job_parameter import StartSigningJobParameter, StartSigningJobParameterDict


class CodeSigning(SdkBaseModel):
    aws_signer_job_id: Optional[str] = Field(default=UNSET, alias="awsSignerJobId")
    """The ID of the AWSSignerJob which was created to sign the file."""

    start_signing_job_parameter: Optional[StartSigningJobParameter] = Field(
        default=UNSET, alias="startSigningJobParameter"
    )
    custom_code_signing: Optional[CustomCodeSigning] = Field(default=UNSET, alias="customCodeSigning")


class CodeSigningDict(TypedDict):
    aws_signer_job_id: NotRequired[str]
    start_signing_job_parameter: NotRequired[StartSigningJobParameterDict]
    custom_code_signing: NotRequired[CustomCodeSigningDict]
